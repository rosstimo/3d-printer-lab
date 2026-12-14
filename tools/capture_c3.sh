#!/usr/bin/env bash
# Focused, read-only C3 capture from FW. No G-code, restart or config changes.
set -euo pipefail
umask 077
cd "$(dirname "${BASH_SOURCE[0]}")/.."

if [[ $# != 3 ]]; then
    echo "Usage: bash tools/capture_c3.sh SSH_TARGET RUN_NAME before|after" >&2
    exit 2
fi
host=$1
run=$2
stage=$3
[[ "$host" =~ ^[a-zA-Z0-9_][a-zA-Z0-9_.@-]*$ ]]
[[ "$run" =~ ^c3-[a-zA-Z0-9_-]+$ ]]
case "$stage" in before|after) ;; *) exit 2 ;; esac
[[ -z "$(git status --porcelain)" ]] || { echo "Stop: dirty checkout"; exit 1; }
root="raw-captures/$run"
out="$root/$stage"
mkdir -p "$root"
if [[ "$stage" != before ]]; then
    test -f "$root/before/complete.txt" || { echo "Stop: before capture not complete"; exit 1; }
fi
mkdir "$out"
mkdir -p "$HOME/.ssh"
ssh_opts=(-o ControlMaster=auto -o ControlPersist=30m -o "ControlPath=$HOME/.ssh/cr10-c3-%C")

echo "=== C3 $stage: inspect printer state (read-only) ==="
ssh "${ssh_opts[@]}" "$host" python3 - > "$out/status.json" <<'REMOTE'
import datetime
import glob
import json
import urllib.parse
import urllib.request
objects = ["configfile", "extruder", "heater_bed", "toolhead",
           "bed_mesh", "print_stats", "idle_timeout", "gcode_move"]
opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
def get(path):
    with opener.open("http://127.0.0.1:7125" + path, timeout=20) as r:
        return json.load(r)["result"]
available = get("/printer/objects/list")["objects"]
objects += [x for x in available if x == "input_shaper" or x == "resonance_tester" or x.split()[0] in ("adxl345", "lis2dw", "lis3dh", "mpu9250", "icm20948")]
data = {"available_objects": available,
        "device_paths": sorted(glob.glob("/dev/serial/by-id/*") + glob.glob("/dev/spidev*") + glob.glob("/dev/i2c-*")),
        "captured_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "printer": get("/printer/info"),
        "objects": get("/printer/objects/query?" + "&".join(
            urllib.parse.quote(x, safe="") for x in objects))["status"]}
if not set(objects) <= data["objects"].keys():
    raise SystemExit("Missing requested objects")
print(json.dumps(data, indent=2, allow_nan=False))
REMOTE

echo "=== C3 $stage: check state and display motion settings ==="
python3 - "$out/status.json" <<'LOCAL'
import json
import sys
from pathlib import Path
d = json.loads(Path(sys.argv[1]).read_text())
o = d["objects"]
c = o["configfile"]
checks = {
    "ready": d["printer"]["state"] == "ready",
    "not printing or paused": o["print_stats"]["state"] not in ("printing", "paused")
        and o["idle_timeout"]["state"] in ("Idle", "Ready"),
    "both heater targets zero": o["extruder"]["target"] == o["heater_bed"]["target"] == 0,
    "no pending SAVE_CONFIG": c["save_config_pending"] is False
        and not c["save_config_pending_items"],
}
for k, v in checks.items():
    print("PASS" if v else "FAIL", k)
s = c["settings"]
for section, keys in (
    ("printer", ("kinematics", "max_velocity", "max_accel", "minimum_cruise_ratio",
                 "square_corner_velocity", "max_z_velocity", "max_z_accel")),
    ("input_shaper", ("shaper_type_x", "shaper_type_y", "shaper_freq_x", "shaper_freq_y",
                      "damping_ratio_x", "damping_ratio_y")),
    ("resonance_tester", ("accel_chip", "accel_chip_x", "accel_chip_y", "probe_points",
                          "accel_per_hz", "min_freq", "max_freq")),
):
    print(section, json.dumps({k: s[section].get(k) for k in keys} if section in s else None))
print("Runtime motion limits:", json.dumps({k: o["toolhead"].get(k) for k in
      ("max_velocity", "max_accel", "square_corner_velocity", "minimum_cruise_ratio", "homed_axes")}))
print("Configured sensor sections:", json.dumps([k for k in s if k.split()[0] in
      ("adxl345", "lis2dw", "lis3dh", "mpu9250", "icm20948", "resonance_tester")]))
print("Device paths (private; presence is not proof of sensor):", json.dumps(d["device_paths"]))
print("Temperatures:", o["extruder"]["temperature"], o["heater_bed"]["temperature"])
if not all(checks.values()):
    raise SystemExit("Stop: unexpected state; retained status for review")
LOCAL

echo "=== C3 $stage: capture configuration directory (read-only) ==="
ssh "${ssh_opts[@]}" "$host" python3 - capture --source     'config=/home/biqu/printer_data/config' < tools/capture_files.py > "$out/config.tar.gz"

echo "=== C3 $stage: verify archive integrity and coverage ==="
python3 tools/capture_files.py verify "$out/config.tar.gz" > "$out/archive-verification.json"
python3 - "$out/archive-verification.json" "$out/config.tar.gz" <<'LOCAL'
import json
import sys
import tarfile
from pathlib import Path
d = json.loads(Path(sys.argv[1]).read_text())
print(json.dumps(d, indent=2))
if d["integrity"] != "PASS" or d["coverage"] != "complete_for_selected_sources":
    raise SystemExit("Stop: archive coverage requires review")
with tarfile.open(sys.argv[2], "r:gz") as a:
    if a.getmember("files/config/printer.cfg").size <= 0:
        raise SystemExit("Stop: printer.cfg missing or empty")
LOCAL

if [[ "$stage" != before ]]; then
    echo "=== C3 $stage: compare saved settings with before ==="
    python3 - "$root/before/status.json" "$out/status.json" "$out/changes.json" <<'LOCAL'
import json
import sys
from pathlib import Path
a, b = [json.loads(Path(p).read_text())["objects"]["configfile"] for p in sys.argv[1:3]]
changes = {}
for kind in ("config", "settings"):
    old, new = a[kind], b[kind]
    rows = []
    for section in sorted(old.keys() | new.keys()):
        x, y = old.get(section, {}), new.get(section, {})
        for key in sorted(x.keys() | y.keys()):
            if key not in x or key not in y or x[key] != y[key]:
                rows.append({"section": section, "option": key,
                             "old_present": key in x, "new_present": key in y,
                             "old": x.get(key), "new": y.get(key)})
    changes[kind] = rows
Path(sys.argv[3]).write_text(json.dumps(changes, indent=2, allow_nan=False) + "\n")
for row in changes["settings"]:
    print(row["section"], row["option"], ":", row["old"], "->", row["new"])
print("Explicit option differences:", len(changes["config"]))
print("Resolved option differences:", len(changes["settings"]))
LOCAL
fi
git rev-parse HEAD > "$out/commit.txt"
printf '%s\n' "PASS: focused C3 $stage capture complete" > "$out/complete.txt"
cat "$out/complete.txt"
echo "Private evidence: $out"
