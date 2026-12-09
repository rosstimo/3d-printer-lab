#!/usr/bin/env python3
"""Capture explicitly selected files to a private tar.gz stream; verify without extraction."""
import argparse
import datetime
import hashlib
import io
import json
import os
from pathlib import Path
import re
import stat
import sys
import tarfile

MANIFEST = "manifest.json"


def utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def add_bytes(archive, name, data):
    info = tarfile.TarInfo(name)
    info.size = len(data)
    info.mode = 0o600
    archive.addfile(info, io.BytesIO(data))


def capture(output, sources, max_bytes):
    labels = [label for label, _ in sources]
    if len(set(labels)) != len(labels) or any(
        not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", label) for label in labels
    ):
        raise ValueError("Source labels must be unique and alphanumeric with optional _ or -")
    manifest = {"schema_version": 1, "kind": "file-capture",
                "started_at": utc(), "max_file_bytes": max_bytes,
                "sources": [], "entries": []}
    with tarfile.open(fileobj=output, mode="w|gz") as archive:
        def walk(path, name):
            record = {"source_path": str(path), "member": name}
            manifest["entries"].append(record)
            try:
                link = path.is_symlink()
                if link:
                    record["symlink_target"] = os.readlink(path)
                before = path.stat()
                if stat.S_ISDIR(before.st_mode):
                    if link:
                        record["status"] = "skipped_symlink_directory"
                        return
                    record["status"] = "directory"
                    for child in sorted(path.iterdir(), key=lambda p: p.name):
                        walk(child, name + "/" + child.name)
                    return
                if not stat.S_ISREG(before.st_mode):
                    record["status"] = "skipped_special_file"
                    return
                if before.st_size > max_bytes:
                    record.update(status="skipped_size_limit", size=before.st_size)
                    return
                with path.open("rb") as stream:
                    opened = os.fstat(stream.fileno())
                    if not stat.S_ISREG(opened.st_mode):
                        record["status"] = "skipped_special_file"
                        return
                    data = stream.read(max_bytes + 1)
                    after = os.fstat(stream.fileno())
                if len(data) > max_bytes:
                    record["status"] = "skipped_size_limit"
                    return
                def signature(s):
                    return (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns)
                stable = (signature(before) == signature(opened) == signature(after)
                          and len(data) == after.st_size)
                add_bytes(archive, name, data)
                record.update(status="captured" if stable else "captured_changed_during_read",
                              size=len(data), sha256=digest(data),
                              mtime_ns=opened.st_mtime_ns,
                              mode=oct(stat.S_IMODE(opened.st_mode)))
            except FileNotFoundError as exc:
                record.update(status="missing", error=str(exc))
            except OSError as exc:
                record.update(status="error", error=str(exc))
        for label, raw_path in sources:
            path = Path(raw_path).expanduser().absolute()
            manifest["sources"].append({"label": label, "path": str(path)})
            walk(path, "files/" + label)
        manifest["finished_at"] = utc()
        add_bytes(archive, MANIFEST, json.dumps(manifest, indent=2).encode("utf-8"))
    return manifest


def verify(path):
    with tarfile.open(path, mode="r:gz") as archive:
        members = archive.getmembers()
        names = [m.name for m in members]
        if len(names) != len(set(names)) or any(not m.isfile() for m in members):
            raise ValueError("Duplicate or non-regular archive members")
        manifest = json.load(archive.extractfile(MANIFEST))
        if manifest.get("schema_version") != 1 or manifest.get("kind") != "file-capture":
            raise ValueError("Unsupported manifest")
        records = [r for r in manifest["entries"] if r["status"] in
                   ("captured", "captured_changed_during_read")]
        expected = {r["member"] for r in records}
        if len(expected) != len(records) or set(names) != expected | {MANIFEST}:
            raise ValueError("Archive membership differs from manifest")
        for record in records:
            member = archive.getmember(record["member"])
            if member.size != record["size"]:
                raise ValueError("Size mismatch: " + member.name)
            h = hashlib.sha256()
            with archive.extractfile(member) as stream:
                for block in iter(lambda: stream.read(1024 * 1024), b""):
                    h.update(block)
            if h.hexdigest() != record["sha256"]:
                raise ValueError("Hash mismatch: " + member.name)
        counts = {}
        for record in manifest["entries"]:
            status = record["status"]
            counts[status] = counts.get(status, 0) + 1
        issues = [r for r in manifest["entries"] if r["status"] not in
                  ("captured", "directory")]
        return {"integrity": "PASS", "coverage": "review" if issues else "complete_for_selected_sources",
                "counts": counts, "issues": issues}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    acquire = sub.add_parser("capture")
    acquire.add_argument("--source", action="append", required=True, metavar="LABEL=PATH")
    acquire.add_argument("--max-file-mib", type=int, default=64)
    check = sub.add_parser("verify")
    check.add_argument("archive")
    args = parser.parse_args()
    if args.action == "capture":
        if args.max_file_mib <= 0 or any("=" not in s for s in args.source):
            parser.error("Provide LABEL=PATH sources and a positive size limit")
        sources = [s.split("=", 1) for s in args.source]
        if any(not path for _, path in sources):
            parser.error("Source path cannot be empty")
        capture(sys.stdout.buffer, sources, args.max_file_mib * 1024 * 1024)
    else:
        print(json.dumps(verify(args.archive), indent=2))


if __name__ == "__main__":
    main()
