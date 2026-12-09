# As-found software provenance

Captured 2026-12-09 17:09:12 UTC. Source: private provenance review bundle, independently verified against its manifest. These are installed versions or checkout identities, not proof all code is loaded. Last reported MCU version comes from earlier shutdown snapshot.

| Component | Version | Commit |
|---|---|---|
| OrcaSlicer | 2.3.1-7 | Native package |
| Klipper | v0.14.0-8-gf7e0207c | f7e0207c4e82c1961476874aad070b1dfc76667e |
| Moonraker | v0.11.0-11-g73e8d79 | 73e8d797660c157ba5740820bef4238c5537e731 |
| Mainsail | v2.19.0 | Distributed web assets |
| Mainsail-config | v1.2.1-1-gff3869a | ff3869a621db17ce3ef660adbbd3fa321995ac42 |
| KlipperScreen | v0.4.7-255-ge2612d7 | e2612d7c4bbf1c1752fc594132b4305d8dacb2a4 |
| Crowsnest | v5.0.12-3-g13d772b | 13d772b1ebd43bc872b5a676c2391d181634ae6d |
| Sonar | v0.2.0-2-g74494cc | 74494cc37e415e7c43e9e497d53fbabc252a5b40 |
| Moonraker-timelapse | v0.0.1-143-gc7fff11 | c7fff11e542b95e0e15b8bb1443cea8159ac0274 |
| Print-area bed mesh | v1.2.1-21-g53451c9 | 53451c9dedd331c2ead0fbd0f55ee15c37d41b1f |
| Klipper MCU | v0.12.0-192-gb7f7b8a3 | Last reported firmware |

All eight checkouts reported empty short status except Moonraker (untracked moonraker/components/timelapse.py). Installed source provenance requires capturing this add-on separately. No private serial numbers, host identifiers or network addresses retained here.

## USB evidence

Kernel USB disconnect 2026-12-07 21:51:22 UTC. Re-enumeration of same device 2026-12-09 16:33:18 UTC. VID/PID 1d50:614e, product stm32g0b1xx, manufacturer Klipper, CDC ACM driver. Persistent serial link observed; ttyACM index changed. Physical cause unresolved. No proof firmware mismatch caused disconnection.

## Operator clarification and add-on verification

Operator reports manually switching printer power off when not in use and switching it on after initial discovery on December 9. USB disconnect/reconnect is consistent with this normal power cycle. Readiness after power-on still needs verification. The untracked Moonraker timelapse.py is a symbolic link to moonraker-timelapse/component/timelapse.py; target bytes captured and verified (SHA-256 1e0d9732de69535a62566cb259dbe8061188c871e9ac4b39bccf61310bc0a590).
