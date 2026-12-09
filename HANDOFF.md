# Handoff

## Current state

P0 accepted at 8105e4cf8895603241e4c22901851d23793bc6fa. I1a initial discovery accepted. I1b stored-file capture accepted for selected available sources based on user-side archive verification and independent manifest/report consistency review; actual archives remain local. I1b supplementary sources and I1c runtime capture in progress on feature/software-inventory.

## Evidence reviewed (2026-12-09)

- OrcaSlicer package orca-slicer-bin 2.3.1-7. 865 files captured, 40 directories, no reported exceptions. Current and backup user trees have identical file names and SHA-256 hashes for all 29 files. Packaged resources discovered under /opt/orca-slicer/resources/profiles; package lists 7786 JSON profiles. Capture packaged defaults separately.
- CB1: 36 captured files, 4 directories, one missing current MCU build .config. Klipper checkout v0.14.0-8-gf7e0207c; Moonraker checkout v0.11.0-11-g73e8d79. Loaded process/MCU versions still pending.
- Current printer.cfg matches the last two December 4 backups; the earliest December 4 backup matches historical staged printer.cfg. Three distinct content hashes in the sequence. Controller config matches staged historical copy.
- Historical staging symlinks for Mainsail, print-area mesh and timelapse resolve to live files. Do not treat these as original historical content; extract original targets from original backup.
- Original archive member listing contains Klipper .config, autoconf.h, klipper.bin, klipper.elf, klipper.dict, original macro targets and earlier calibration G-code. Verify the original checksum before recovery. Historical build is not evidence of currently flashed firmware.

## Next steps

1. Test GET-only Moonraker snapshot tool (synthetic tests and actual printer host), capture exposed runtime state, loaded config, server config and database namespace inventory. No G-code or writes.
2. Capture installed packaged Orca profiles; recover selected historical files from the verified original archive. Preserve originals and review omissions.
3. Capture consistent database preferences, diagnostic logs, software provenance and selected print jobs; review actual settings and dependencies.
4. Keep all raw evidence local; review sanitized copies before publishing. No calibration before baseline acceptance.

## Constraints

Public repo. Never commit credentials, private network details, raw backups or unreviewed captures. No service restarts, package updates, heating, movement or configuration edits during inventory. No automatic deployment. Physical hardware still requires inspection.
