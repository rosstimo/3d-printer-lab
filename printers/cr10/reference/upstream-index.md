# I3 upstream reference index (preliminary)

Retrieved 2026-12-09. The following GitHub refs resolved to the listed commits. Hardware sources are manufacturer reference snapshots at retrieval, not evidence that they match the production revision or original firmware of this printer. Software sources are anchored to the captured versions in [software-versions.md](software-versions.md). No source files or binaries have been copied into this repository. Applicable file-level licenses must be checked before any redistribution; upstream links preserve access to original license notices. This index is not an I3 acceptance or a configuration recommendation.

## Hardware

| Component | Pinned upstream snapshot | Scope and limitations |
|---|---|---|
| Original CR-10 | [cc66e1d3cf2f4ee3c0f563175c67518c487bbfca](https://github.com/Creality3DPrinting/CR-10/tree/cc66e1d3cf2f4ee3c0f563175c67518c487bbfca) | Factory family candidate; exact 2017 unit revision not established. |
| SKR Mini E3 V3.0 | [d7fd822006628143222d1c3c8cdea85ffee29e66](https://github.com/bigtreetech/BIGTREETECH-SKR-mini-E3/tree/d7fd822006628143222d1c3c8cdea85ffee29e66) | Use hardware/BTT SKR MINI E3 V3.0/Hardware for manual, schematic and pinout; firmware/V3.0/Klipper for vendor example. Do not substitute V3.0.1. |
| BTT Pi V1.2 | [c4f8f6b054862cfda1bb49858676095339fea2f8](https://github.com/bigtreetech/BTT-Pi/tree/c4f8f6b054862cfda1bb49858676095339fea2f8) | Candidate host revision; physical label pending. |
| TFT35 SPI V2.1 | [4485281d6c91e4b84f09aab9b3390adb087814e3](https://github.com/bigtreetech/TFT35-SPI/tree/4485281d6c91e4b84f09aab9b3390adb087814e3) | Use v2/Hardware; connected but not configured. |
| SFS V2.0 | [cfacc9a9630255bf735c1696e6a52b10a89cb8ba](https://github.com/bigtreetech/smart-filament-detection-module/tree/cfacc9a9630255bf735c1696e6a52b10a89cb8ba) | Owned, disconnected; exact label pending. |

Operator identifies the original 2017-generation CR-10 and reports no identification labels. Treat the pinned factory source as a family reference; exact production revision remains unknown. A factory source repository may reflect a different production revision. Do not import stock hardware or firmware defaults into the installed inventory. BLTouch revision, dual-Z retrofit manufacturer, hotend, extruder, power supply and other installed equipment remain unidentified or partially identified; add specific references only when purchase or configuration evidence supports identification. Hotend and fans are confirmed stock by the operator.

## Software

| Component | Pinned upstream source | Scope and limitations |
|---|---|---|
| Klipper | [f7e0207c4e82c1961476874aad070b1dfc76667e](https://github.com/Klipper3d/klipper/tree/f7e0207c4e82c1961476874aad070b1dfc76667e) | Captured host checkout; docs and config examples. |
| Moonraker | [73e8d797660c157ba5740820bef4238c5537e731](https://github.com/Arksine/moonraker/tree/73e8d797660c157ba5740820bef4238c5537e731) | Captured checkout; local timelapse link separately recorded. |
| OrcaSlicer | [f2d10a0b5760c142e532e09f26fabd485579234c](https://github.com/OrcaSlicer/OrcaSlicer/tree/f2d10a0b5760c142e532e09f26fabd485579234c) | v2.3.1 tag resolves here; installed native package 2.3.1-7 not proven byte-identical. Retain captured package presets. |
| Mainsail | [5fb9e77fb9f4e60cf0725d9dc7f57cf7b84bbd70](https://github.com/mainsail-crew/mainsail/tree/5fb9e77fb9f4e60cf0725d9dc7f57cf7b84bbd70) | v2.19.0 tag resolves here; distributed assets not compared. |
| Mainsail-config | [ff3869a621db17ce3ef660adbbd3fa321995ac42](https://github.com/mainsail-crew/mainsail-config/tree/ff3869a621db17ce3ef660adbbd3fa321995ac42) | Captured checkout. |
| KlipperScreen | [e2612d7c4bbf1c1752fc594132b4305d8dacb2a4](https://github.com/KlipperScreen/KlipperScreen/tree/e2612d7c4bbf1c1752fc594132b4305d8dacb2a4) | Captured checkout. |
| Crowsnest | [13d772b1ebd43bc872b5a676c2391d181634ae6d](https://github.com/mainsail-crew/crowsnest/tree/13d772b1ebd43bc872b5a676c2391d181634ae6d) | Captured checkout. |
| Sonar | [74494cc37e415e7c43e9e497d53fbabc252a5b40](https://github.com/mainsail-crew/sonar/tree/74494cc37e415e7c43e9e497d53fbabc252a5b40) | Captured checkout. |
| Moonraker-timelapse | [c7fff11e542b95e0e15b8bb1443cea8159ac0274](https://github.com/mainsail-crew/moonraker-timelapse/tree/c7fff11e542b95e0e15b8bb1443cea8159ac0274) | Captured checkout. |

Still open: exact source repository for the captured print-area bed mesh add-on (53451c9dedd331c2ead0fbd0f55ee15c37d41b1f); full historical MCU source commit corresponding to v0.12.0-192-gb7f7b8a3 and flashed-binary identity; native Orca package provenance and historical local profile inheritance. Resolve only as required by I3/I4; keep the original captured material distinct from reference defaults.

## Next

Use purchase history and captured configuration for remaining I2 identification; no photo survey or disassembly requested. Identify applicable factory-family documents and relevant source files at pinned commits. Record license information for materials selected for retention and any unresolved applicability. No printer motion, heating, configuration changes or gantry repair in this phase. I1g operator acceptance is still pending.
