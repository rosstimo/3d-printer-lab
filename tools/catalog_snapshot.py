#!/usr/bin/env python3
"""Build a private settings catalog from an existing, hash-identified snapshot.

No network access, printer commands, or edits to captured source files.
"""
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path


def pointer(*parts):
    return "/" + "/".join(str(p).replace("~", "~0").replace("/", "~1")
                          for p in parts)


def catalog(data, source_sha256):
    if data["kind"] != "moonraker-snapshot" or data["schema_version"] != 1:
        raise ValueError("Unsupported snapshot")
    if data["coverage"] != "complete_for_listed_objects" or data["objects_missing"]:
        raise ValueError("Incomplete snapshot")
    requests = data["requests"]

    def result(name):
        record = requests[name]
        if record["status"] != "ok" or record["http_status"] != 200:
            raise ValueError("Unsuccessful request: " + name)
        return record["body"]["result"]

    objects = result("object_snapshot")["status"]
    if set(objects) != set(data["objects_requested"]):
        raise ValueError("Object coverage mismatch")
    configfile = objects["configfile"]
    server = result("server_config")
    obj_root = ("requests", "object_snapshot", "body", "result", "status")
    server_root = ("requests", "server_config", "body", "result")
    rows = []
    coverage = []

    def add(component, layer, sections, root):
        if not isinstance(sections, dict):
            raise ValueError("Expected sections for " + component + "/" + layer)
        count = 0
        for section, options in sorted(sections.items()):
            if not isinstance(options, dict):
                raise ValueError("Expected options in " + section)
            for option, value in sorted(options.items()):
                rows.append({"component": component, "layer": layer,
                             "section": section, "option": option,
                             "value": value, "unit": None,
                             "source_pointer": pointer(*root, section, option)})
                count += 1
        coverage.append({"component": component, "layer": layer,
                         "sections": sorted(sections), "options": count})

    add("klipper", "loaded_explicit", configfile["config"],
        (*obj_root, "configfile", "config"))
    add("klipper", "resolved", configfile["settings"],
        (*obj_root, "configfile", "settings"))
    add("moonraker", "loaded_explicit", server["orig"], (*server_root, "orig"))
    add("moonraker", "resolved", server["config"], (*server_root, "config"))
    runtime = {name: value for name, value in objects.items() if name != "configfile"}
    runtime["configfile"] = {k: v for k, v in configfile.items()
                             if k not in ("config", "settings")}
    add("klipper", "runtime_observed", runtime, obj_root)
    return {"schema_version": 1, "kind": "snapshot-settings-catalog",
            "privacy": "Private derived evidence; may contain credentials and identifiers.",
            "source_sha256": source_sha256,
            "snapshot_started_at": data["started_at"],
            "snapshot_finished_at": data["finished_at"],
            "printer_state": result("printer_info")["state"],
            "coverage": coverage, "rows": rows,
            "limitations": [
                "Loaded explicit configuration is not a disk-file inventory.",
                "Runtime values are point-in-time, not a synchronized job trace.",
                "Values retain JSON types; units not yet annotated.",
                "File/line origins, defaults, Orca inheritance and G-code ownership remain separate work.",
                "Empty sections are retained in coverage rather than emitted as options."]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", required=True, type=Path)
    parser.add_argument("--sha256", required=True)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    raw = args.snapshot.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != args.sha256:
        raise ValueError("Snapshot SHA-256 mismatch")
    report = catalog(json.loads(raw), digest)
    os.umask(0o077)
    args.output.mkdir(mode=0o700, parents=True, exist_ok=False)
    with (args.output / "catalog.json").open("x") as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
        stream.write("\n")
    with (args.output / "catalog.csv").open("x", newline="") as stream:
        fields = ["component", "layer", "section", "option", "value_json",
                  "unit", "source_pointer"]
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for row in report["rows"]:
            writer.writerow({**{k: row[k] for k in fields if k != "value_json"},
                             "value_json": json.dumps(row["value"], allow_nan=False)})
    print("Snapshot SHA-256:", digest)
    print("Printer state:", report["printer_state"])
    for item in report["coverage"]:
        print(item["component"], item["layer"], len(item["sections"]),
              "sections,", item["options"], "options")
    print("Total rows:", len(report["rows"]))
    print("Private output:", args.output)


if __name__ == "__main__":
    main()
