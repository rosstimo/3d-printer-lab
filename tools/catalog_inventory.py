#!/usr/bin/env python3
"""CR-10 offline inventory of verified I1 captures. Private outputs only."""
import argparse
from collections import Counter, defaultdict
import csv
import fnmatch
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import posixpath
import re
import tarfile

from capture_files import verify
from catalog_snapshot import catalog, pointer

INPUTS = {
    "snapshot": ("*.json", "cd71cb3c1c9e017d0611ebd8d082b5677db68476a583a4e1b34d4b4993e311d5"),
    "cb1": ("*.tar.gz", "2ce3b3c0ca7bea21e89131765a781dddd30ccd2878f2d724005df309c75e6a27"),
    "fw": ("*.tar.gz", "db62bbcd443c1df71fbe4660aad38a19a1590f7e9649fc6f4c87e15dab931459"),
    "orca_reference": ("*.tar.gz", "adb7101cb529ff9fd32f448906dfb9a09c08e769af44b8be79367ffae5711e8b"),
    "diagnostics": ("*.tar.gz", "6eb2d154fe9d4013be1e982c2a4a06a6543221c1ac8c282d0f1dbb51b26f1ce0"),
}
# The acquisition record, not a new capture, determines the inputs.

def sha(data):
    return hashlib.sha256(data).hexdigest()


def locate(root, inputs):
    found = {}
    for pattern in sorted({p for p, _ in inputs.values()}):
        wanted = {h for p, h in inputs.values() if p == pattern}
        matches = defaultdict(list)
        for path in sorted(root.rglob(pattern)):
            if path.is_file() and not path.is_symlink():
                with path.open("rb") as stream:
                    digest = hashlib.file_digest(stream, "sha256").hexdigest()
                if digest in wanted:
                    matches[digest].append(path)
        for key, (p, digest) in inputs.items():
            if p != pattern:
                continue
            if not matches[digest]:
                raise ValueError("Missing verified input: " + key + " " + digest)
            found[key] = {"sha256": digest, "path": str(matches[digest][0]),
                          "identical_copies": [str(x) for x in matches[digest]]}
    return found


def archive_files(path):
    verify(path)
    with tarfile.open(path, "r:gz") as archive:
        for member in archive:
            if member.name != "manifest.json":
                yield member.name, archive.extractfile(member).read()


def cfg_options(text):
    """Conservative text inventory, not the Klipper/Moonraker parser."""
    section, saved, last = "", False, None
    rows, includes, notes = [], [], []
    for line, raw in enumerate(text.splitlines(), 1):
        if raw.startswith("#*#") and "SAVE_CONFIG" in raw:
            saved, last = True, None
            continue
        if saved and raw.startswith("#*#"):
            raw = raw[3:]
            if raw.startswith(" "):
                raw = raw[1:]
        elif saved:
            continue
        clean = raw.strip()
        if not clean or clean.startswith(("#", ";")) or (saved and set(clean) <= {"-", "="}):
            continue
        if saved and clean.startswith("DO NOT EDIT THIS BLOCK OR BELOW."):
            continue
        header = re.fullmatch(r"\[([^\]]+)\]\s*(?:[#;].*)?", clean)
        if header:
            section, last = header[1], None
            if section.startswith("include "):
                includes.append({"line": line, "pattern": section[8:].strip()})
            continue
        if raw[:1].isspace() and last is not None:
            last["value"] += "\n" + raw
            last["end_line"] = line
            continue
        match = re.match(r"([^:=\s][^:=]*?)\s*[:=]\s*(.*)$", clean)
        if match:
            last = {"section": section, "option": match[1].strip(),
                    "value": match[2], "line": line, "end_line": line,
                    "layer": "stored_autosave" if saved else "stored_text"}
            rows.append(last)
        else:
            notes.append(line)
    return rows, includes, notes


def profile_kind(path):
    parts = PurePosixPath(path).parts
    return next((kind for kind in ("machine", "filament", "process")
                 if kind in parts[:-1]), None)


def profile_index(files, source, issues):
    profiles = []
    for member, raw in files:
        kind = profile_kind(member)
        if not kind or not member.endswith(".json"):
            continue
        try:
            obj = json.loads(raw)
            if not isinstance(obj, dict):
                raise ValueError("not a JSON object")
        except (UnicodeError, ValueError) as exc:
            issues.append({"source": source, "member": member, "error": str(exc)})
            continue
        name = obj.get("name") or PurePosixPath(member).stem
        if not isinstance(name, str):
            issues.append({"source": source, "member": member, "error": "invalid name"})
            continue
        profiles.append({"source": source, "member": member, "sha256": sha(raw),
                         "kind": kind, "name": name, "data": obj})
    return profiles


def profile_chains(profiles):
    """Exact-name candidates; a local saved base is a historical overlay, not live resolution."""
    index = defaultdict(list)
    for p in profiles:
        index[p["kind"], p["name"]].append(p)
    def identity(p):
        return p["source"] + ":" + p["member"]
    chains = []
    for root in profiles:
        if root["source"] != "fw" or not root["member"].startswith("files/orca-user/") or "/base/" in root["member"]:
            continue
        chain, edges, seen = [], [], set()
        current = root
        while True:
            key = identity(current)
            if key in seen:
                state = "cycle"
                break
            seen.add(key)
            chain.append(current)
            parent = current["data"].get("inherits")
            if not parent:
                state = "chain_end"
                break
            if not isinstance(parent, str):
                state = "unsupported_parent"
                break
            candidates = index.get((current["kind"], parent), [])
            localbase = str(PurePosixPath(root["member"]).parent / "base") + "/"
            preferred = [p for p in candidates if p["source"] == "fw"
                         and p["member"].startswith(localbase)]
            # Never silently select one of several different content candidates.
            pool = preferred or candidates
            edges.append({"child": key, "parent_name": parent,
                          "candidates": [identity(p) for p in candidates],
                          "local_base_preferred": bool(preferred)})
            if not pool:
                state = "missing_parent"
                break
            if len({p["sha256"] for p in pool}) != 1:
                state = "ambiguous_parent"
                break
            current = sorted(pool, key=identity)[0]
        overlay = {}
        for p in reversed(chain):
            for option, value in p["data"].items():
                if option not in {"name", "inherits", "type", "version", "from", "setting_id"}:
                    overlay[option] = {"value": value, "origin": identity(p)}
        chains.append({"root": identity(root), "kind": root["kind"],
                       "name": root["name"], "state": state, "edges": edges,
                       "chain": [identity(p) for p in chain], "overlay": overlay})
    return chains


def gcode_inventory(text):
    rows, commands, counts, block = [], [], Counter(), False
    markers = []
    for line, raw in enumerate(text.splitlines(), 1):
        if raw.lstrip().startswith(";"):
            comment = raw.lstrip()[1:].strip()
            marker = comment.upper()
            if marker in {"CONFIG_BLOCK_START", "CONFIG = BEGIN"}:
                block = True
                markers.append(line)
            elif marker in {"CONFIG_BLOCK_END", "CONFIG = END"}:
                block = False
                markers.append(line)
            else:
                match = re.fullmatch(r"([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*)", comment)
                if match:
                    rows.append({"line": line, "option": match[1], "value": match[2],
                                 "layer": "job_config_block" if block else "job_comment"})
            continue
        code = raw.split(";", 1)[0].strip()
        if not code:
            continue
        match = re.match(r"([GMT]\d+(?:\.\d+)?|[A-Za-z_][A-Za-z_0-9]*)", code, re.I)
        command = match[1].upper() if match else "UNPARSED"
        counts[command] += 1
        if command not in {"G0", "G1", "G2", "G3"}:
            commands.append({"line": line, "command": command, "text": code})
    return {"settings": rows, "command_counts": dict(counts), "non_motion_commands": commands,
            "config_markers": markers, "config_block_unclosed": block}


def match_job_profiles(settings, chains):
    keys = {"printer_settings_id": "machine", "print_settings_id": "process",
            "filament_settings_id": "filament"}
    matches = []
    for row in settings:
        if row["option"] not in keys:
            continue
        kind = keys[row["option"]]
        value = row["value"].strip().strip('"')
        candidates = [p["root"] for p in chains if p["kind"] == kind
                      and p["name"] == value]
        matches.append({"line": row["line"], "option": row["option"], "value": row["value"],
                        "kind": kind, "exact_name_candidates": candidates})
    return matches



def compare_job_profiles(settings, matches, chains):
    """Show literal job/profile evidence side by side, not inferred equality."""
    roots = {root for match in matches for root in match["exact_name_candidates"]}
    result = []
    for chain in chains:
        if chain["root"] not in roots:
            continue
        for row in settings:
            candidate = chain["overlay"].get(row["option"])
            if candidate is None:
                continue
            result.append({"job_line": row["line"], "option": row["option"],
                           "job_layer": row["layer"], "job_value": row["value"],
                           "profile_root": chain["root"], "chain_state": chain["state"],
                           "candidate_value": candidate["value"],
                           "candidate_origin": candidate["origin"],
                           "comparison": "literal_string_equal" if row["value"] == candidate["value"]
                           else "different_representation_or_value"})
    return result

def unit_for(component, section, option):
    # Only explicitly reviewed, unambiguous keys. No guessed conversions.
    if component == "klipper":
        if option in {"nozzle_diameter", "filament_diameter", "rotation_distance", "position_min",
                      "position_max", "position_endstop", "z_offset", "x_offset", "y_offset",
                      "max_extrude_only_distance"}:
            return "mm"
        if option in {"max_velocity", "max_z_velocity", "max_extrude_only_velocity", "homing_speed",
                      "square_corner_velocity", "velocity"}:
            return "mm/s"
        if option in {"max_accel", "max_z_accel", "max_extrude_only_accel"}:
            return "mm/s^2"
        if option in {"min_temp", "max_temp", "min_extrude_temp", "heater_temp", "temperature", "target"} and (
                section in {"extruder", "heater_bed"} or section.startswith(("heater_fan ", "temperature_sensor "))):
            return "degC"
        if option in {"run_current", "hold_current"} and section.startswith("tmc"):
            return "A RMS"
        if section == "extruder" and option == "pressure_advance":
            return "s"
    return None


def build(inputs):
    snapshot = json.loads(Path(inputs["snapshot"]["path"]).read_bytes())
    report = catalog(snapshot, inputs["snapshot"]["sha256"])
    rows = report.pop("rows")
    for row in rows:
        row.update(source="snapshot", member=None, line=None)
    issues, includes, cfg_members = [], [], []
    for member, raw in archive_files(inputs["cb1"]["path"]):
        if not member.startswith(("files/config/", "files/historical-config/")) or not member.endswith((".cfg", ".conf")):
            continue
        cfg_members.append(member)
        try:
            options, links, notes = cfg_options(raw.decode("utf-8"))
        except UnicodeError as exc:
            issues.append({"member": member, "error": str(exc)})
            continue
        component = "moonraker" if PurePosixPath(member).name == "moonraker.conf" else "klipper" if member.endswith(".cfg") else "host_addon"
        for option in options:
            rows.append({**option, "component": component, "source": "cb1", "member": member,
                         "source_pointer": None, "member_sha256": sha(raw)})
        includes.extend({"member": member, **link} for link in links)
        if notes:
            issues.append({"member": member, "unparsed_lines": notes})
    for link in includes:
        pattern = posixpath.normpath(posixpath.join(posixpath.dirname(link["member"]), link["pattern"]))
        link["captured_candidates"] = sorted(m for m in cfg_members if fnmatch.fnmatchcase(m, pattern))
    profiles = profile_index(archive_files(inputs["fw"]["path"]), "fw", issues)
    profiles += profile_index(archive_files(inputs["orca_reference"]["path"]), "orca_reference", issues)
    chains = profile_chains(profiles)
    profile_hashes = {p["source"] + ":" + p["member"]: p["sha256"] for p in profiles}
    for p in profiles:
        if p["source"] != "fw":
            continue
        for option, value in p["data"].items():
            rows.append({"component": "orca", "layer": "stored_profile",
                         "section": p["name"], "option": option, "value": value,
                         "source": p["source"], "member": p["member"],
                         "member_sha256": p["sha256"], "line": None,
                         "source_pointer": pointer(option)})
    for chain in chains:
        for option, setting in chain["overlay"].items():
            rows.append({"component": "orca", "layer": "candidate_overlay",
                         "section": chain["name"], "option": option, "value": setting["value"],
                         "source": setting["origin"].split(":", 1)[0],
                         "member": setting["origin"].split(":", 1)[1],
                         "member_sha256": profile_hashes[setting["origin"]],
                         "line": None, "source_pointer": pointer(option),
                         "profile_root": chain["root"], "chain_state": chain["state"]})
    jobs = []
    with tarfile.open(inputs["diagnostics"]["path"], "r:gz") as archive:
        manifest = json.load(archive.extractfile("manifest.json"))
    job_members = {r["member"]: r["source_path"] for r in manifest["entries"]
                   if r["status"] in ("captured", "captured_changed_during_read")
                   and r["source_path"].lower().endswith(".gcode")}
    for member, raw in archive_files(inputs["diagnostics"]["path"]):
        if member not in job_members and not member.lower().endswith(".gcode"):
            continue
        job = gcode_inventory(raw.decode("utf-8", errors="strict"))
        job.update(member=member, sha256=sha(raw), source_path=job_members.get(member),
                   profile_matches=match_job_profiles(job["settings"], chains))
        job["profile_comparisons"] = compare_job_profiles(
            job["settings"], job["profile_matches"], chains)
        jobs.append(job)
        for setting in job["settings"]:
            rows.append({**setting, "component": "orca", "section": member,
                         "source": "diagnostics", "member": member,
                         "member_sha256": job["sha256"], "source_pointer": None})
    if not jobs:
        issues.append({"source": "diagnostics", "error": "No G-code member recognized"})
    for row in rows:
        row["unit"] = unit_for(row["component"], row["section"], row["option"])
        row["source_sha256"] = inputs[row["source"]]["sha256"]
    return {"schema_version": 1, "privacy": "PRIVATE; unredacted derived settings",
            "inputs": inputs, "snapshot": report, "rows": rows, "includes": includes,
            "config_members": cfg_members, "profile_index": [
                {k: v for k, v in p.items() if k != "data"} for p in profiles],
            "profile_chains": chains, "jobs": jobs, "issues": issues,
            "counts": dict(Counter(r["component"] + "/" + r["layer"] for r in rows)),
            "limitations": ["Stored text is a lexical inventory, not a loaded config parser.",
                            "Include candidates are not proof of effective include order.",
                            "Profile overlays are historical candidates, not Orca-resolved settings.",
                            "G-code commands were emitted, not proven executed.",
                            "Units are annotated only for reviewed keys; other units remain unknown.",
                            "Host preferences, database values and profile cross-category ownership remain separate."]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("raw-captures"))
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    os.umask(0o077)
    report = build(locate(args.root, INPUTS))
    args.output.mkdir(mode=0o700, parents=True, exist_ok=False)
    with (args.output / "inventory.json").open("x") as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
    fields = ["component", "layer", "section", "option", "value_json", "unit",
              "source", "source_sha256", "member", "member_sha256", "line",
              "end_line", "source_pointer", "profile_root", "chain_state"]
    with (args.output / "inventory.csv").open("x", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for row in report["rows"]:
            writer.writerow({**{k: row.get(k) for k in fields},
                             "value_json": json.dumps(row["value"], allow_nan=False)})
    summary = {k: report[k] for k in ("counts", "issues", "limitations")}
    summary.update(profile_chains=Counter(p["state"] for p in report["profile_chains"]),
                   jobs=[{"member": j["member"], "sha256": j["sha256"],
                          "settings": len(j["settings"]), "commands": j["command_counts"],
                          "profile_matches": j["profile_matches"],
                          "profile_comparisons": len(j["profile_comparisons"])}
                         for j in report["jobs"]])
    with (args.output / "summary.json").open("x") as stream:
        json.dump(summary, stream, indent=2)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
