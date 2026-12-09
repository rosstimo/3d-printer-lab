#!/usr/bin/env python3
"""Bundle explicitly selected local evidence into one private review ZIP.

Run from repository root. No upload or configuration change is performed.
"""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import subprocess
import zipfile

from capture_files import verify


def package(root, output, paths):
    root = root.resolve()
    evidence = (root / "raw-captures").resolve()
    selected = []
    names = set()
    for path in paths:
        path = path.resolve(strict=True)
        if not path.is_relative_to(evidence) or not path.is_file() or not path.stat().st_size:
            raise ValueError("Not a nonempty raw capture file: " + str(path))
        name = path.relative_to(root).as_posix()
        if name in names:
            raise ValueError("Duplicate input: " + name)
        names.add(name)
        validation = None
        if path.name.endswith(".tar.gz"):
            validation = verify(path)
        elif path.suffix == ".json":
            with path.open() as stream:
                json.load(stream)
        selected.append((path, name, validation))
    if not selected:
        raise ValueError("No evidence selected")
    def git(*args):
        return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()
    manifest = {"schema_version": 1, "kind": "review-package",
                "created_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
                "commit": git("rev-parse", "HEAD"), "branch": git("branch", "--show-current"),
                "git_status": git("status", "--porcelain"),
                "privacy": "Private review only; inspect before sharing. No automatic redaction.",
                "files": []}
    os.umask(0o077)
    with output.open("xb") as raw, zipfile.ZipFile(raw, "w", zipfile.ZIP_DEFLATED) as bundle:
        for path, name, validation in selected:
            data = path.read_bytes()
            manifest["files"].append({"member": name, "size": len(data),
                                      "sha256": hashlib.sha256(data).hexdigest(),
                                      "archive_verification": validation})
            bundle.writestr(name, data)
        bundle.writestr("review-manifest.json", json.dumps(manifest, indent=2))
    with zipfile.ZipFile(output) as bundle:
        if bundle.testzip() is not None:
            raise ValueError("ZIP integrity failed")
        for entry in manifest["files"]:
            if hashlib.sha256(bundle.read(entry["member"])).hexdigest() != entry["sha256"]:
                raise ValueError("ZIP member hash mismatch")
    return manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("paths", nargs="+", type=Path)
    args = parser.parse_args()
    report = package(Path.cwd(), args.output.expanduser(), args.paths)
    print("PASS:", len(report["files"]), "files packaged")
    print("Private review ZIP:", args.output)


if __name__ == "__main__":
    main()
