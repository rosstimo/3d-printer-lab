#!/usr/bin/env bash
# FW: prepare a matching MCU binary on CB1, without flashing or restarting.
# Usage: bash tools/prepare_c1_firmware.sh user@host path/to/historical-build.log
set -euo pipefail
umask 077
cd "$(git rev-parse --show-toplevel)"
test "$#" -eq 2
host="$1"
historical="$(realpath "$2")"
target=f7e0207c4e82c1961476874aad070b1dfc76667e
test "$(git branch --show-current)" = feature/c1-basic-checks
test -z "$(git status --porcelain)"
test "$(sha256sum "$historical" | cut -d' ' -f1)" = 9739cdde5fa4794ece3c1f8e0b0cd87403859a53d498534576ae3198ac6482e5
stamp="$(date -u +%Y%m%dT%H%M%SZ)"
remote="c1-firmware-build-$stamp"
out="$PWD/raw-captures/c1b-$stamp"
zip="$HOME/Downloads/cr10-c1b-build-$stamp.zip"
mkdir -m 700 "$out"
cp "$historical" "$out/historical.config"
printf 'Remote build directory: %s\nTarget: %s\n' "$remote" "$target" > "$out/build.log"
files=("$out/historical.config" "$out/build.log")
if (
    set -euo pipefail
    ssh "$host" "mkdir -m 700 '$remote'" || exit 1
    scp "$out/historical.config" "$host:$remote/historical.config" || exit 1
    ssh "$host" bash -s -- "$remote" "$target" <<'CB1'
set -euo pipefail
umask 077
stage="$HOME/$1"
target="$2"
source="$HOME/klipper"
cd "$stage"
echo "=== Read-only current status and pending settings ==="
curl -fsS --max-time 15 'http://127.0.0.1:7125/printer/objects/query?webhooks=state&print_stats=state&extruder=temperature,target&heater_bed=temperature,target&mcu=mcu_version&configfile=warnings,save_config_pending,save_config_pending_items' > pending.json
python3 -m json.tool pending.json
python3 - <<'PY'
import json
s = json.load(open("pending.json"))["result"]["status"]
assert s["webhooks"]["state"] == "ready"
assert s["print_stats"]["state"] in ("standby", "complete", "cancelled", "error")
assert s["extruder"]["target"] == s["heater_bed"]["target"] == 0
assert "save_config_pending_items" in s["configfile"]
print("PASS: idle, zero heater targets; pending values retained (not saved)")
PY
echo "=== Source and compiler ==="
test "$(git -C "$source" rev-parse HEAD)" = "$target"
test -z "$(git -C "$source" status --porcelain)"
git -C "$source" describe --always --tags --dirty
arm-none-eabi-gcc --version
command -v make
command -v arm-none-eabi-objcopy
echo "=== Isolated local checkout ==="
git clone --local --no-hardlinks --no-checkout "$source" "$stage/source"
cd "$stage/source"
git checkout --detach "$target"
test "$(git rev-parse HEAD)" = "$target"
test "$(git describe --always --tags)" = "$(git -C "$source" describe --always --tags)"
test -z "$(git status --porcelain)"
cp "$stage/historical.config" .config
make olddefconfig
echo "=== Historical versus regenerated configuration ==="
diff -u "$stage/historical.config" .config || test "$?" -eq 1
for key in \
    'CONFIG_MACH_STM32=y' \
    'CONFIG_MACH_STM32G0B1=y' \
    'CONFIG_MCU="stm32g0b1xx"' \
    'CONFIG_STM32_FLASH_START_2000=y' \
    'CONFIG_FLASH_APPLICATION_ADDRESS=0x8002000' \
    'CONFIG_FLASH_SIZE=0x20000' \
    'CONFIG_STM32_CLOCK_REF_8M=y' \
    'CONFIG_CLOCK_REF_FREQ=8000000' \
    'CONFIG_CLOCK_FREQ=64000000' \
    'CONFIG_STM32_USB_PA11_PA12=y' \
    'CONFIG_USBSERIAL=y' \
    'CONFIG_USB_SERIAL_NUMBER_CHIPID=y' \
    'CONFIG_INITIAL_PINS=""'
do
    grep -Fx "$key" .config
done
echo "=== Build only ==="
make -j2
test -s out/klipper.bin
test -s out/klipper.dict
test "$(stat -c %s out/klipper.bin)" -le 122880
arm-none-eabi-size out/klipper.elf
sha256sum .config out/klipper.bin out/klipper.dict
echo "=== Original source unchanged ==="
test "$(git -C "$source" rev-parse HEAD)" = "$target"
test -z "$(git -C "$source" status --porcelain)"
echo "PASS: build complete; no flash or restart"
CB1
) >> "$out/build.log" 2>&1; then
    echo "Build command passed"
    printf 'PASS\n' > "$out/build-result.txt"
else
    echo "REVIEW: build or preflight failed; retaining log"
    printf 'REVIEW\n' > "$out/build-result.txt"
fi
files+=("$out/build-result.txt")
# Retain any available evidence, even for a partial build.
for pair in 'pending.json:pending.json' 'source/.config:new.config' \
    'source/out/klipper.bin:klipper.bin' 'source/out/klipper.dict:klipper.dict'
do
    from="$(printf '%s' "$pair" | cut -d: -f1)"
    to="$(printf '%s' "$pair" | cut -d: -f2)"
    if scp "$host:$remote/$from" "$out/$to" >> "$out/build.log" 2>&1 && test -s "$out/$to"; then
        files+=("$out/$to")
    else
        printf 'REVIEW: unavailable artifact %s\n' "$from" >> "$out/build.log"
        if grep -qx PASS "$out/build-result.txt"; then
            printf 'REVIEW\n' > "$out/build-result.txt"
        fi
    fi
done
cat "$out/build-result.txt"
tail -n 35 "$out/build.log"
python3 -B tools/package_evidence.py --output "$zip" "${files[@]}"
sha256sum "$zip"
thunar "$HOME/Downloads"

