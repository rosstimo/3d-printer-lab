#!/usr/bin/env python3
"""Recover selected regular-file contents from a historical tar archive.

Resolve archive links within the archive only, never extract a filesystem tree.
Keep the destination private and retain provenance for each recovered member.
"""
import argparse
import hashlib
import json
import posixpath
import tarfile
from pathlib import Path


def recover(archive_path, destination, wanted):
    if len(set(wanted.values())) != len(wanted):
        raise ValueError("Duplicate destination names")
    if any(Path(n).name != n or n in (".", "..", "", "historical-recovery.json")
           for n in wanted.values()):
        raise ValueError("Destination names must be simple filenames")
    records = {}
    with tarfile.open(archive_path, "r:gz") as archive:
        members = {}
        for member in archive.getmembers():
            members.setdefault(member.name, []).append(member)

        def unique(name):
            matches = members.get(name, [])
            if len(matches) != 1:
                raise ValueError("Missing or ambiguous archive member: " + name)
            return matches[0]

        for source, name in wanted.items():
            record = {"file": name, "chain": [], "status": "error"}
            records[source] = record
            try:
                current = source
                seen = set()
                while True:
                    if current in seen:
                        raise ValueError("Archive link cycle")
                    seen.add(current)
                    member = unique(current)
                    kind = ("file" if member.isfile() else "hardlink" if member.islnk()
                            else "symlink" if member.issym() else "unsupported")
                    record["chain"].append({"member": current, "type": kind,
                                            "linkname": member.linkname})
                    if member.isfile():
                        break
                    if member.islnk():
                        target = member.linkname
                    elif member.issym():
                        target = (member.linkname.lstrip("/") if member.linkname.startswith("/")
                                  else posixpath.join(posixpath.dirname(current), member.linkname))
                    else:
                        raise ValueError("Unsupported member type")
                    # Absolute symlinks are interpreted as paths in the backed-up
                    # filesystem rooted at the archive, never on the current host.
                    current = posixpath.normpath(target)
                    if current.startswith(("/", "../")) or current == "..":
                        raise ValueError("Link escapes archive root")
                h = hashlib.sha256()
                size = 0
                with archive.extractfile(member) as stream, (destination / name).open("xb") as output:
                    for block in iter(lambda: stream.read(1024 * 1024), b""):
                        output.write(block)
                        h.update(block)
                        size += len(block)
                if size != member.size:
                    raise ValueError("Recovered size differs from archive header")
                record.update(status="captured", size=size, sha256=h.hexdigest(),
                              resolved_member=current)
            except (OSError, ValueError, tarfile.TarError) as exc:
                record["error"] = str(exc)
    report = {"schema_version": 1, "kind": "historical-recovery",
              "files": records,
              "missing": sorted(k for k, v in records.items() if v["status"] != "captured")}
    with (destination / "historical-recovery.json").open("x") as f:
        json.dump(report, f, indent=2)
    return report


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("archive", type=Path)
    p.add_argument("destination", type=Path)
    p.add_argument("--member", action="append", required=True, metavar="ARCHIVE_PATH=FILENAME")
    a = p.parse_args()
    pairs = [s.split("=", 1) for s in a.member]
    if any(len(x) != 2 for x in pairs) or len(dict(pairs)) != len(pairs):
        p.error("Provide unique ARCHIVE_PATH=FILENAME pairs")
    report = recover(a.archive, a.destination, dict(pairs))
    print(json.dumps(report, indent=2))
    return bool(report["missing"])


if __name__ == "__main__":
    raise SystemExit(main())
