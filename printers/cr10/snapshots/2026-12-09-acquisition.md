# As-found software acquisition record

Date: 2026-12-09. This is a sanitized evidence index, not a deployable configuration or B1 acceptance. Original captures remain private on the workstation. No credentials, host addresses, hardware serial IDs or database values included.

## Evidence index

All five review ZIP CRC checks passed. All manifest-listed review members in the four manifest-bearing ZIPs matched sizes and SHA-256. Five tar archives independently checked for exact captured-member membership and SHA-256/size: 9459 captured file entries total (not unique content).

| Artifact | Captured files | SHA-256 |
|---|---:|---|
| fw-config.tar.gz | 865 | db62bbcd443c1df71fbe4660aad38a19a1590f7e9649fc6f4c87e15dab931459 |
| cb1-config.tar.gz | 36 | 2ce3b3c0ca7bea21e89131765a781dddd30ccd2878f2d724005df309c75e6a27 |
| cb1-diagnostics.tar.gz | 11 | 6eb2d154fe9d4013be1e982c2a4a06a6543221c1ac8c282d0f1dbb51b26f1ce0 |
| orca-reference.tar.gz | 8546 | adb7101cb529ff9fd32f448906dfb9a09c08e769af44b8be79367ffae5711e8b |
| addon-config.tar.gz | 1 | 398541d92213b485c8bd1c61ffe71ae565e4fafa3a6e89f2c340d6cd46edfb84 |
| historical-recovery.json | report, 8 successes | 4bf449bd75661070517f871da8ebd53e4a944274e391d923039c137ff19eeb3f |
| database-inventory.json | report | 61103073afaa8c097d34a321bba4b78cff78778448a047712809fa71c21a7844 |
| readiness snapshot | 41 objects | fdba6a8271725d49b7bdd5845737056f0acaa24b3b8bc8c68812a285b96ad564 |
| restart report | report | 1edae61a69983871168a3bdf9b13dee6518df4dc3fa9a010ae464f3f4fc0cb67 |
| post-restart snapshot | 41 objects | cd71cb3c1c9e017d0611ebd8d082b5677db68476a583a4e1b34d4b4993e311d5 |

The database snapshot hash matches its inventory report. Historical recovery hashes describe recovered files; the historical binaries themselves were not independently examined. Original backup checksum verified by operator on FW.

## Coverage ledger

| Domain | Status | Limitation or next gate |
|---|---|---|
| Source discovery | Captured | Selected paths only |
| Stored Klipper, Moonraker and ancillary config | Captured | Active inclusion distinct from file presence; public deployment files not yet prepared |
| Historical configuration | Captured | Original link targets recovered, report retained; original backup remains private |
| Runtime/loaded config | Captured | Point-in-time before and after recovery; not full print trace |
| Orca saved and packaged profiles | Captured | Legacy parents absent in packaged library; local bases retained; exact resolution I4 |
| Job evidence | Captured | Cube G-code and logs; original editable project not supplied; no synchronized full-job telemetry |
| Persistent Moonraker DB | Captured | Private, contains authentication fields; browser-local storage separate |
| Software provenance | Captured | Eight checkout identities, add-on symlink target; not complete host package/dependency lock |
| MCU build | Partial | Current build config absent; historical build recovered; flashed binary identity not established |
| Host services | Partial | Service files/env and logs captured, not all drop-ins, dependency closure, OS/network restoration state |
| Browser-local preferences | Deferred | UI-only coverage unless a preference affects machine commands; review later |
| Factory hardware and physical correctness | Deferred | I2/I3; no inference of verified installed parts from config |

## Disposition

I1f coverage review complete for this bounded scope. I1g sanitized acquisition record prepared for operator review; not a complete restore kit. Accept remaining gaps explicitly before closing I1. Further capture is required if later analysis establishes a missing dependency. I4/A1-A3 and B1 remain open. No calibration implied. See initial-audit.md, software-versions.md and maintenance recovery report for settings findings.
