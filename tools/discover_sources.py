#!/usr/bin/env python3
"""Read-only source discovery. Output is private JSON; review before sharing."""
import argparse
import datetime
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess


def command(argv):
    if not shutil.which(argv[0]):
        return {"argv": argv, "status": "not_installed"}
    try:
        p = subprocess.run(argv, capture_output=True, text=True,
                           errors="replace", timeout=15, check=False)
        return {"argv": argv, "status": "ok" if p.returncode == 0 else "failed",
                "returncode": p.returncode, "stdout": p.stdout.strip(),
                "stderr": p.stderr.strip()}
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {"argv": argv, "status": "error", "error": str(exc)}


def inspect(path):
    result = {"path": str(path)}
    try:
        path.stat()
        result["resolved"] = str(path.resolve())
        if path.is_dir():
            result["status"] = "directory"
            result["entries"] = sorted(p.name for p in path.iterdir())
        else:
            result["status"] = "file"
            result["size"] = path.stat().st_size
    except FileNotFoundError:
        result["status"] = "missing"
    except OSError as exc:
        result.update(status="error", error=str(exc))
    return result


def discover(role):
    home = Path.home()
    xdg_config = Path(os.environ.get("XDG_CONFIG_HOME") or home / ".config")
    xdg_data = Path(os.environ.get("XDG_DATA_HOME") or home / ".local/share")
    paths = []
    commands = []
    if role == "workstation":
        paths = [xdg_config / "OrcaSlicer",
                 xdg_config / "orca-slicer",
                 xdg_data / "OrcaSlicer",
                 home / ".var/app/io.github.softfever.OrcaSlicer/config/OrcaSlicer",
                 home / ".var/app/io.github.softfever.OrcaSlicer/data",
                 Path("/usr/share/OrcaSlicer"),
                 Path("/usr/share/orca-slicer"),
                 home / "backups/btt-pi"]
        commands = [
            ["flatpak", "info", "io.github.softfever.OrcaSlicer"],
            ["pacman", "-Q", "orca-slicer"],
            ["pacman", "-Q", "orca-slicer-bin"],
            ["pacman", "-Q", "orcaslicer"],
        ]
    else:
        paths = [home / "printer_data", home / "printer_data/config",
                 home / "printer_data/logs", home / "printer_data/database",
                 home / "printer_data/systemd", home / "klipper",
                 home / "klipper/.config", home / "moonraker",
                 home / "mainsail", home / "klipper_config",
                 home / "restore-staging", Path("/dev/serial/by-id")]
        for service in ("klipper", "moonraker", "nginx"):
            commands.append(["systemctl", "show", service,
                             "--property=LoadState,ActiveState,SubState,FragmentPath,ExecStart,User,WorkingDirectory"])
        for project in ("klipper", "moonraker"):
            commands.append(["git", "-C", str(home / project),
                             "describe", "--always", "--tags", "--dirty"])
    return {
        "schema_version": 1,
        "kind": "source-discovery",
        "role": role,
        "captured_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "platform": {"system": platform.system(), "release": platform.release(),
                     "machine": platform.machine(), "python": platform.python_version()},
        "executables": {name: shutil.which(name) for name in
                        ("orca-slicer", "OrcaSlicer", "orcaslicer", "flatpak",
                         "pacman", "python3", "git", "systemctl")},
        "paths": [inspect(p) for p in dict.fromkeys(paths)],
        "commands": [command(c) for c in commands],
        "limitations": [
            "Candidate paths only; absence is not proof that software is absent.",
            "No source file contents, API objects, or effective settings captured.",
            "AppImage and custom installations may require manual path discovery.",
            "Output may contain local paths or service arguments; keep private."
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("role", choices=("workstation", "printer-host"))
    args = parser.parse_args()
    print(json.dumps(discover(args.role), indent=2))


if __name__ == "__main__":
    main()
