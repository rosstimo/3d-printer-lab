# Initial configuration and print audit, 2026-12-09

## Evidence and scope

Review ZIP contains FW and CB1 config archives, diagnostics archive and historical recovery report. Independent verification found 912 captured archive members, all matching their manifest SHA-256 values and exact archive membership. Diagnostics archive SHA-256 6eb2d154fe9d4013be1e982c2a4a06a6543221c1ac8c282d0f1dbb51b26f1ce0 matches user-side output. Historical recovery report has eight successes and no missing members; the recovered binaries themselves were not uploaded. Packaged Orca archive was verified on FW, not independently here.

## Findings

| Finding | Evidence | Disposition |
|---|---|---|
| Pressure advance 0.569 | Klipper resolved startup 0; saved eSUN PLA+ GREY - CR-10 filament profile enables PA and sets 0.569; cube G-code line 96 sets same value; retained runtime agrees | Intentional slicer override; calibration validity pending |
| Mesh | Cube G-code lines 74–82 heat to 210/60, home, run BED_MESH_CALIBRATE PROFILE="default", home again | Full mesh per execution of this start code; new mesh pending SAVE_CONFIG |
| Includes | printer.cfg lines 1,11 include mainsail.cfg and SKR-mini-E3-V3.0-klipper.cfg only | Print-area mesh and timelapse files not loaded by this config |
| Motion | Controller config lines 162–165 sets velocity 100, accel 500, Z velocity 10, Z accel 100; cube footer travel_speed 150, emit_machine_limits_to_gcode 0; no M204 or SET_VELOCITY_LIMIT in executable code | Travel requests exceed configured velocity; firmware limits apply; time estimator settings require review |
| Retraction | Cube footer use_firmware_retraction 0, length 2, retract speed 60, deretract speed 40; explicit relative E moves | Slicer-owned retraction; resolved Klipper extrude-only speed 26.608 mm/s may constrain requested pure E moves |
| Print geometry | Cube footer printable area 300 x 300, height 400; Klipper travel limits X 0–319, Y 0–308, Z -10–400 | Different concepts, physically verify usable bed and probe bounds |
| Timing | Orca estimate 27m21s; retained print duration 2085.578 s, total 2754.561 s | Print duration ~27% above estimate; startup and end overhead not included in print duration difference; exact attribution pending |
| Firmware | Host v0.14.0-8-gf7e0207c, MCU last reported v0.12.0-192-gb7f7b8a3; two missing-feature warnings | Planned maintenance after preserving evidence; not proven shutdown cause |
| Shutdown | klippy.log lines 74923–74925 EOF, timeout and lost MCU communication. Moonraker log Dec 7 21:51:28 reports shutdown. Earlier Dec 4 log shows similar EOF/timeout after heater targets zero | USB transport disappeared or closed; physical cause unknown. Kernel diagnostics needed |
| Historical configuration | Original restored printer.cfg vs Dec 4 saved config changes only mesh values; next distinct hash changes whitespace only. Controller configuration unchanged | Two distinct semantic mesh versions on disk plus unsaved runtime mesh |
| Historical macros | Original archive recovery hashes agree with current three macro hashes; Mainsail symlink resolves to client.cfg | Historical content equality supported by recovery report |
| Mainsail | Captured .version v2.19.0 | Recorded |

## Profiles

Cube footer identifies machine CR-10, process 0.20mm TimR, filament eSUN PLA+ GREY - CR-10. All three saved profiles have matching local user/base parent names. Treat base profiles as historical/local snapshots, not proof of Orca 2.3.1 inheritance resolution. Other custom profiles reference MyKlipper and My Generic PLA; exact resolution pending. Do not equate slicer defaults with factory hardware settings.

## Pending

Capture consistent persistent preferences, kernel/service logs, installed add-on provenance, selected packaged profile contents. Build full per-option inventory and verify inheritance against slicer-resolved project/job settings. Hardware inspection, firmware maintenance and calibration remain pending. No printer configuration changed.
