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

| Print-area bed mesh | [53451c9dedd331c2ead0fbd0f55ee15c37d41b1f](https://github.com/Turge08/print_area_bed_mesh/tree/53451c9dedd331c2ead0fbd0f55ee15c37d41b1f) | Origin confirmed by captured Moonraker update manager configuration. Not included by active printer.cfg. |
| Historical Klipper MCU | [b7f7b8a346388cc32d80b6e6f60e5fdb4cbd3ce6](https://github.com/Klipper3d/klipper/tree/b7f7b8a346388cc32d80b6e6f60e5fdb4cbd3ce6) | Short hash from reported v0.12.0-192-gb7f7b8a3 resolves upstream; not proof of flashed binary identity. |

Native Orca package provenance and historical local profile inheritance remain open for I4. Keep original captured material distinct from reference defaults.

## Specific verified source files for I4

File existence checked at the pinned commits on 2026-12-09.

| Reference | Intended use |
|---|---|
| [2017 CR-10 Klipper example](https://github.com/Klipper3d/klipper/blob/f7e0207c4e82c1961476874aad070b1dfc76667e/config/printer-creality-cr10-2017.cfg) | Factory-family geometry and mechanical starting point; original AVR controller, not a drop-in config |
| [SKR Mini E3 V3.0 Klipper example](https://github.com/Klipper3d/klipper/blob/f7e0207c4e82c1961476874aad070b1dfc76667e/config/generic-bigtreetech-skr-mini-e3-v3.0.cfg) | STM32G0B1 board pin mappings and driver starting point; example bed dimensions not applicable |
| [Klipper config reference](https://github.com/Klipper3d/klipper/blob/f7e0207c4e82c1961476874aad070b1dfc76667e/docs/Config_Reference.md) | Option semantics, defaults and units |
| [Klipper G-code reference](https://github.com/Klipper3d/klipper/blob/f7e0207c4e82c1961476874aad070b1dfc76667e/docs/G-Codes.md) | Runtime commands and overrides |
| [Klipper status reference](https://github.com/Klipper3d/klipper/blob/f7e0207c4e82c1961476874aad070b1dfc76667e/docs/Status_Reference.md) | Observed runtime fields |
| [Moonraker configuration](https://github.com/Arksine/moonraker/blob/73e8d797660c157ba5740820bef4238c5537e731/docs/configuration.md) | Server options |
| [Moonraker printer API](https://github.com/Arksine/moonraker/blob/73e8d797660c157ba5740820bef4238c5537e731/docs/external_api/printer.md) | Capture API semantics |
| [Orca Creality profile index](https://github.com/OrcaSlicer/OrcaSlicer/blob/f2d10a0b5760c142e532e09f26fabd485579234c/resources/profiles/Creality.json) | Packaged reference profile families, not a substitute for missing legacy parents |
| [Orca PrintConfig source](https://github.com/OrcaSlicer/OrcaSlicer/blob/f2d10a0b5760c142e532e09f26fabd485579234c/src/libslic3r/PrintConfig.cpp) | Option definitions and units |

License references checked: [Creality README](https://github.com/Creality3DPrinting/CR-10/blob/cc66e1d3cf2f4ee3c0f563175c67518c487bbfca/README.md) declares GPLv3 hardware/software and CC BY-SA 4.0 documentation; [Klipper COPYING](https://github.com/Klipper3d/klipper/blob/f7e0207c4e82c1961476874aad070b1dfc76667e/COPYING) and [Moonraker LICENSE](https://github.com/Arksine/moonraker/blob/73e8d797660c157ba5740820bef4238c5537e731/LICENSE) contain GPLv3; [Orca LICENSE.txt](https://github.com/OrcaSlicer/OrcaSlicer/blob/f2d10a0b5760c142e532e09f26fabd485579234c/LICENSE.txt) contains AGPLv3. Other file-specific terms remain unreviewed; BTT root LICENSE lookup did not resolve. No reference content has been redistributed.

I3 bounded reference collection ready for review. Exact factory production revision and actual flashed binary remain unknown, and precise component manuals can be added when needed. This is not acceptance of hardware or configuration.

## Next

Proceed to I4 using the captured configuration and pinned references. Use purchase history and captured configuration for any remaining I2 identification; no photo survey or disassembly requested. Record license information for materials selected for retention and any unresolved applicability. No printer motion, heating, configuration changes or gantry repair in this phase. I1g operator acceptance is still pending.
