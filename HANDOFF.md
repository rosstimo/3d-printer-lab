# Handoff

## Current state

P0 accepted at 8105e4cf8895603241e4c22901851d23793bc6fa. I1a initial discovery accepted. I1b initial stored files and packaged reference capture verified by user-side tests/reports; original archives remain private. I1c point-in-time runtime snapshot accepted for listed objects, but printer state is shutdown, not an operational baseline. I1e historical MCU provenance partially recovered.

## Evidence reviewed (2026-12-09)

- OrcaSlicer package 2.3.1-7. Initial capture 865 files, 40 directories, no exceptions. Packaged reference capture 8546 files, 261 directories, no exceptions. Original archives not independently rehashed here.
- CB1 initial capture 36 files, 4 directories, missing current MCU build .config. Original archive checksum verified on workstation. Historical staging symlinks for Mainsail, print-area mesh and timelapse resolve to live targets; not proof of original historical content.
- All six synthetic tests passed at 04fde004e82f46583539e355c959e167a845e776. Runtime snapshot hash verified; all six GET requests and all 41 listed objects returned successfully.
- Runtime Klipper host v0.14.0-8-gf7e0207c; Moonraker v0.11.0-11-g73e8d79; last reported MCU v0.12.0-192-gb7f7b8a3. Two deprecated MCU feature warnings. MCU reported stm32g0b1xx at 64 MHz. Historical build config matches MCU family, clock and USB interface, with 8 KiB bootloader offset and 8 MHz reference; does not establish flashed binary identity.
- Klipper shutdown: lost MCU communication; last recorded cube job complete. Preserve logs and retained state before troubleshooting or restart. No cause established. Runtime values are retained host state, not live hardware measurements.
- Startup config contains 35 sections / 157 option entries; resolved settings contain 38 sections / 359 entries (202 additional section/key pairs). Additional entries include defaults and derived values, not necessarily independent parameters.
- Pressure advance startup 0.0 vs last reported runtime 0.569; source not yet traced. Saved bed mesh differs from runtime mesh; save_config_pending true. Do not SAVE_CONFIG during as-found acquisition. Neither START_PRINT nor END_PRINT nor print-area mesh macro appears in loaded config; disk file existence is not proof of activation.
- Historical selective extraction stopped at a non-regular archive member. New archive-only link resolver and synthetic test added; tests and real archive recovery pending. Preserve partial output.

## Next steps

1. Run all synthetic tests and recover historical regular-file bytes through archive-only link resolution. Record link chain, errors and hashes.
2. Preserve diagnostic logs, actual selected config contents and prior cube G-code before any restart. Review local evidence for secrets before sharing.
3. Capture consistent persistent preferences, add-on versions and remaining firmware provenance. Build parameter inventory and inspect Orca inheritance and exact G-code.
4. Document shutdown separately from settings baseline; restore printer readiness only after retained evidence has been captured and physical cause checked.
5. Review sanitized artifacts before publishing. No calibration before baseline acceptance.

## Constraints

Public repo. Never commit credentials, private network details, raw backups or unreviewed captures. No restarts, package updates, SAVE_CONFIG, heating, movement or configuration edits during inventory. No automatic deployment. Physical hardware still requires inspection.

## Review checkpoint

Independent review ZIP verification passed for all 912 captured archive files. Historical recovery report: 8 successes, no missing; three original macro hashes match current copies. See printers/cr10/config/initial-audit.md. Pressure advance origin traced to filament preset and cube G-code line 96. Full-bed mesh commanded by Orca start G-code; no firmware motion override commands in cube. EOF and timeout recorded after last job; physical cause unresolved. Mainsail v2.19.0. New tools/package_evidence.py creates a private review ZIP from explicitly supplied paths, verifies archives, records SHA-256 and Git state; real-machine smoke test pending. Use one ZIP per checkpoint; no automatic newest-file selection or redaction yet.

## Provenance review checkpoint (2026-12-09)

Review bundle at tested commit bb61931bc6836d2bc3090325087a2400f1b879a8 independently passed ZIP CRC and both manifest SHA-256 checks; clean tree; seven synthetic tests passed. Packaging smoke test accepted (explicit selection, no automatic redaction).

Kernel recorded USB disconnect Dec 7 21:51:22 UTC, matching previously captured Klipper/Moonraker shutdown; same MCU re-enumerated Dec 9 16:33:18 UTC. Persistent serial link present at capture. Physical cause unknown, power-off plausible. No firmware mismatch causal claim. USB VID/PID 1d50:614e matches historical build. Retained shutdown snapshot already captured; readiness not yet rechecked.

Full checkout provenance is in printers/cr10/reference/software-versions.md. Moonraker has untracked moonraker/components/timelapse.py; capture its content/target before assuming checkout fully represents install. Next: consistent private SQLite backup and schema/coverage inventory, packaged Orca JSON reference bytes, then complete settings inventory. Keep database bytes private, no service restart or config change during this checkpoint.

## Persistent settings and power-state checkpoint (2026-12-09)

Latest checkpoint supersedes earlier pending acquisition items above. Review package at cea0eb4fd994143bb671a3f34969fe5b9e0f893c passed ZIP and all three manifest hashes, independent verification of 8547 archive members, and database SHA-256 and SQLite integrity check. Database has five tables, 27 namespace entries, three cube job records (two completed, one cancelled); retain raw DB privately because it includes authentication data. Mainsail persistent settings reviewed; browser-local storage not captured. Untracked timelapse component confirmed symlink into installed add-on repository. Packaged profiles: 8524 files including 7786 JSON, all JSON parse successfully; exact three historical CR-10 parent names not present. Retain local base copies, do not substitute other CR-10 variants. Calibration resources: 15 files; test models: 7.

Operator confirmed manually powering off printer when not in use, then powering on after initial discovery. This explains USB disappearance/reappearance; classify as operator-reported normal power cycle, not unexplained hardware fault. As-found retained state preserved. Next: GET-only readiness check; if shutdown persists, deliberate recovery checkpoint separate from inventory. Do not run SAVE_CONFIG, movement, heating, or flash firmware. Then build per-option inventory and resolve historical Orca inheritance. Use Thunar explicitly for opening review location on FW (xdg-open resolves to lf).

## Readiness recheck (2026-12-09 17:57 UTC)

Review ZIP at 64c908d6443e92fb0eeaaa8803e50e8d6e753361 independently verified: CRC, size and SHA-256 pass, clean tree, six successful GET requests and 41/41 listed objects. Klipper still shutdown with lost-MCU message after operator power-on. Retained PA 0.569 and pending mesh remain; last print complete, heater targets zero, no homed axes. Pre-restart evidence preserved. Next checkpoint is an explicitly operator-executed FIRMWARE_RESTART only, guarded by live device presence, shutdown state, no active print and zero heater targets. Capture response and post-restart state even on failure; compare startup config and runtime against pre-restart snapshot. No SAVE_CONFIG, flash, movement or heating. Use Thunar for review folder.
