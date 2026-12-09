# Handoff

## Current state

P0 accepted on workstation: clean checkout at 8105e4cf8895603241e4c22901851d23793bc6fa. I1a initial source discovery accepted after two successful runs on both machines and review of the second pair of JSON files. Uploaded bytes matched the recorded SHA-256 checksums.

I1b in progress on feature/software-inventory: explicit file acquisition and archive verification implemented, synthetic tests and real captures pending. No machine settings changed.

## Discovery findings (2026-12-09)

- OrcaSlicer native Arch package orca-slicer-bin 2.3.1-7; user configuration root contains user, system, printers, profile backup and OTA data.
- Klipper checkout v0.14.0-8-gf7e0207c; Moonraker checkout v0.11.0-11-g73e8d79. Running service state active. Checkout versions are not proof of loaded process or MCU versions.
- Printer data config contains current files, macros and timestamped historical configurations. Service environment files and Mainsail version files located.
- Current Klipper MCU build .config and /dev/serial/by-id not located. Historical backup and checksum present on workstation.
- Moonraker SQLite database located; consistent export deferred. Orca packaged profile locations require package inventory.

## Next steps

1. Run synthetic acquisition tests, then capture selected stored files privately on both machines. Verify each archive, review omissions and retain evidence outside Git.
2. Verify historical backup checksum and inventory archive members. Locate version-matched Orca packaged resources.
3. Capture Moonraker resolved configuration/runtime state and consistent persistent preferences, plus service and firmware versions.
4. Review sanitized artifacts before committing. Inventory physical hardware and exact-revision references.

## Constraints

Repository is public. No credentials, local IPs, SSIDs, host backups, API tokens, private paths or unreviewed raw data in Git. Do not restart, home, move, heat, send G-code, or modify configuration during inventory. Do not assume configuration proves installed hardware. Preserve raw originals outside Git.
