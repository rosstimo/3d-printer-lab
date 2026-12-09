import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from capture_files import capture
from catalog_inventory import (build, cfg_options, gcode_inventory, locate,
                               match_job_profiles, profile_chains, profile_index)


class InventoryTests(unittest.TestCase):
    def test_config_text(self):
        rows, includes, notes = cfg_options(
            "[include board.cfg]\n[extruder]\nnozzle_diameter: 0.4\n"
            "[gcode_macro TEST]\ngcode:\n    G28\n    M105\n"
            "#*# <----- SAVE_CONFIG ----->\n#*# [bltouch]\n#*# z_offset = 1.2\n")
        self.assertEqual(includes, [{"line": 1, "pattern": "board.cfg"}])
        self.assertEqual(rows[0]["line"], 3)
        self.assertEqual(rows[1]["end_line"], 7)
        self.assertIn("M105", rows[1]["value"])
        self.assertEqual(rows[-1]["layer"], "stored_autosave")
        self.assertEqual(rows[-1]["value"], "1.2")
        self.assertFalse(notes)

    def test_saved_mesh_multiline(self):
        rows, _, notes = cfg_options(
            "#*# <----- SAVE_CONFIG ----->\n"
            "#*# DO NOT EDIT THIS BLOCK OR BELOW. The contents are auto-generated.\n"
            "#*#\n#*# [bed_mesh default]\n#*# points =\n"
            "#*#     0.1, 0.2\n#*#     0.3, 0.4\n#*# x_count = 2\n")
        self.assertFalse(notes)
        self.assertEqual(rows[0]["option"], "points")
        self.assertEqual(rows[0]["end_line"], 7)
        self.assertEqual([[float(v) for v in line.split(",")]
                          for line in rows[0]["value"].splitlines() if line.strip()],
                         [[0.1, 0.2], [0.3, 0.4]])
        self.assertEqual(rows[1]["option"], "x_count")

    def test_profile_candidates(self):
        def profile(path, **values):
            return path, json.dumps(values).encode()
        issues = []
        local = profile_index([
            profile("files/orca-user/default/machine/child.json", name="child",
                    inherits="parent", speed="20"),
            profile("files/orca-user/default/machine/base/parent.json", name="parent",
                    speed="10", nozzle="0.4")], "fw", issues)
        other = profile_index([profile("files/system/machine/parent.json",
                                       name="parent", speed="100")],
                              "orca_reference", issues)
        chain = profile_chains(local + other)[0]
        self.assertEqual(chain["state"], "chain_end")
        self.assertEqual(chain["overlay"]["speed"]["value"], "20")
        self.assertEqual(chain["overlay"]["nozzle"]["value"], "0.4")
        self.assertEqual(len(chain["edges"][0]["candidates"]), 2)
        self.assertEqual(profile_chains(local[:1])[0]["state"], "missing_parent")
        self.assertEqual(profile_chains(local[:1] + other + [
            {**other[0], "member": "files/system/machine/another.json",
             "sha256": "different"}])[0]["state"], "ambiguous_parent")
        self.assertFalse(issues)

    def test_gcode_distinctions(self):
        job = gcode_inventory("; SET_PRESSURE_ADVANCE ADVANCE=1\n"
                              "G28\nSET_PRESSURE_ADVANCE ADVANCE=0.2\n"
                              "G1 X1 F3000\n; CONFIG_BLOCK_START\n"
                              "; printer_settings_id = child\n; CONFIG_BLOCK_END\n")
        self.assertEqual(job["command_counts"]["SET_PRESSURE_ADVANCE"], 1)
        self.assertEqual(job["non_motion_commands"][1]["line"], 3)
        self.assertEqual(job["settings"][0]["layer"], "job_config_block")
        self.assertEqual(match_job_profiles(job["settings"], [
            {"name": "child", "kind": "machine", "root": "fw:child"}])[0]
            ["exact_name_candidates"], ["fw:child"])

    def test_complete_offline_fixture(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "sources"
            source.mkdir()
            def file(name, data):
                p = source / name
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(data)
                return p
            def archive(name, sources):
                p = root / (name + ".tar.gz")
                with p.open("wb") as stream:
                    capture(stream, [(label, str(path)) for label, path in sources],
                            1024 * 1024)
                return p
            def response(value):
                return {"status": "ok", "http_status": 200, "body": {"result": value}}
            objects = {"configfile": {"config": {"extruder": {"nozzle_diameter": "0.4"}},
                                      "settings": {"extruder": {"nozzle_diameter": 0.4}}},
                       "extruder": {"temperature": 20.0}}
            snapshot = {"kind": "moonraker-snapshot", "schema_version": 1,
                        "coverage": "complete_for_listed_objects", "objects_missing": [],
                        "objects_requested": list(objects), "started_at": "t", "finished_at": "t",
                        "requests": {"object_snapshot": response({"status": objects}),
                                     "server_config": response({"orig": {}, "config": {}}),
                                     "printer_info": response({"state": "ready"})}}
            snap = root / "snapshot.json"
            snap.write_text(json.dumps(snapshot))
            file("config/printer.cfg", "[extruder]\nnozzle_diameter: 0.4\n")
            file("user/default/machine/child.json", '{"name":"child","inherits":"parent"}')
            file("ref/machine/parent.json", '{"name":"parent","nozzle":"0.4"}')
            job = file("cube.gcode", "G28\n; CONFIG_BLOCK_START\n; printer_settings_id = child\n; CONFIG_BLOCK_END\n")
            paths = {
                "snapshot": snap,
                "cb1": archive("cb1", [("config", source / "config")]),
                "fw": archive("fw", [("orca-user", source / "user")]),
                "orca_reference": archive("ref", [("reference", source / "ref")]),
                "diagnostics": archive("diagnostics", [("selected-job", job)])}
            wanted = {key: ("*.json" if key == "snapshot" else "*.tar.gz",
                            hashlib.sha256(p.read_bytes()).hexdigest())
                      for key, p in paths.items()}
            inputs = locate(root, wanted)
            report = build(inputs)
            self.assertEqual(report["counts"]["klipper/resolved"], 1)
            self.assertEqual(report["counts"]["klipper/stored_text"], 1)
            self.assertEqual(report["profile_chains"][0]["state"], "chain_end")
            self.assertEqual(report["jobs"][0]["member"], "files/selected-job")
            self.assertEqual(report["jobs"][0]["profile_matches"][0]["exact_name_candidates"],
                             ["fw:files/orca-user/default/machine/child.json"])
            self.assertFalse(report["issues"])
            self.assertTrue(all(r["source_sha256"] for r in report["rows"]))


if __name__ == "__main__":
    unittest.main()
