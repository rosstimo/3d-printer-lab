# C1: basic mechanical/electrical checks and firmware maintenance

Started 2026-12-09 from accepted B1 tag `cr10-as-found-2026-12-09` (53293778abcfebf09fac78cd78ddf09e8e55349d). This is a practical service check for the existing printer, not a new inventory or qualification campaign. Use the accompanying observation sheet for one private review. Record PASS, FAIL, DEFERRED or NOT CHECKED with short observations; do not mark a check passed based solely on software readiness.

## C1a: cold inspection and focused preflight

1. Idle, cool printer; switch off, unplug mains and disconnect USB/other power feeds before handling wiring. No energized enclosure work. Inspect accessible power inlet, protective-earth connections where visible, strain relief, bed and hotend heater/thermistor cables, plugs and terminals for damage, looseness, discoloration or chafing. Do not open a mains PSU or disconnect motor/heater leads while energized. Stop for any suspected unsafe wiring or missing earth; repair before power-up.
2. Inspect belts, pulleys, V-wheels, carriage and bed play, nozzle/hotend mount, probe mount, bed clips and cable routing. Slowly move accessible X/Y axes by hand with power removed; avoid forcing or rapidly back-driving motors. Check both Z screws/couplers/nuts and gantry clearance without changing alignment. Note visible binding or large skew; do not perform the deferred gantry repair.
3. Inspect BLTouch stowed clearance (roughly 2 mm above nozzle per Klipper guide), free pin movement, mount security and potential clip/bed/frame interference. Identify usable bed surface and far-end clearance. No need to travel to hard stops. Unknown physical dimensions may remain unknown.
4. If inspection passes, restore power with axes safely clear of bed/obstructions. Verify probe startup self-test and retraction, no unexpected motion, plausible stable ambient temperatures and zero heater targets. Check current Klipper ready/idle state, exact host and MCU versions and warning strings with focused read-only queries. Preserve results privately. If state is not ready, review before further action; do not automatically restart.
5. Verify the retained historical build config and binary availability from the previously captured backup, not by recapturing inventory. Historical binary identity is not proven. Check board identity from existing evidence and accessible label only if needed. No flash, deliberate heating, homing or config change in this first batch.

## Probe reach: a specific check, not a new geometry calibration

Baseline offsets X=-44, Y=-6 mm. Mesh bounds in probe coordinates: (10,10) to (275,302). Nozzle coordinates are probe minus offset, so far corner requires (319,308), exactly both configured maxima. Near corner (54,16). Positive configured margin at far corner is zero. This does not prove a collision or failed mesh. See ../../printers/cr10/config/combined-audit.md.

Check actual nozzle carriage, probe pin and bed/clip clearance separately. After successful endstop/probe checks and controlled homing (C1c), at a visibly safe Z clearance with probe stowed, approach in small, slow increments, stopping before obstruction. An initial inset target, if confirmed clear, is nozzle (314,303), equivalent to probe (270,297): 5 mm inside configured maxima, not a certified physical margin or an approved new mesh. Check the entire relevant path, not just the corner. Do not deliberately hit an endstop or command a blind far-corner move. Do not run the normal full mesh or start a print until the configured far-corner reach and probe landing surface are verified or a bounded smaller mesh is explicitly accepted. Any geometry edit belongs in a separate reviewed change; no blanket expansion of travel or limits.

## C1b: firmware maintenance, before calibration

Recommended minimum-change target: match the MCU to the currently installed host, pinned Klipper commit f7e0207c4e82c1961476874aad070b1dfc76667e (v0.14.0-8-gf7e0207c). Current MCU v0.12.0-192-gb7f7b8a3, two retained deprecated-feature warnings; earlier power-off/on is not attributed to mismatch. Klipper permits host-only updates when compatible; matching here is planned maintenance, not evidence of failure. Do not update the OS, Moonraker, Mainsail, Orca, add-ons or host Klipper checkout in the same step.

- Before flashing: verify actual running host version, clean source and configuration preservation; compare historical MCU build config with board reference and current build options. Known board SKR Mini E3 V3.0, USB stm32g0b1xx, upstream expects STM32G0B1, 8 KiB bootloader, USB. Verify clock and USB pin options against historical build and upstream defaults rather than guessing. If hardware or settings conflict, stop.
- Preserve a fresh narrowly scoped private copy of active configuration and any existing live build artifacts before maintenance. Retain existing backup and historical build separately. Historical firmware is a possible recovery candidate, not an independently verified exact rollback binary.
- Build at the exact host commit in a separate local checkout/build area; retain full build configuration, log, commit and binary hash. No network update required if source is available locally. Review build evidence before flashing. No automatic flash or config replacement.
- After explicit operator approval, use the controller's SD-card bootloader procedure (FAT32 card with generated firmware.bin at root, power cycle according to board instructions, check renamed file if applicable). This is the controller card, not the BTT Pi system card. Upstream explicitly says normal make flash does not work on this board. Keep the printer idle, heaters off, remain at the machine. Do not overwrite the bootloader. Recheck persistent USB device link and Klipper connection; if link changes, review rather than silently edit printer.cfg.
- Acceptance: reported MCU matches host target source/version (explain any build suffix), warnings reviewed, Klipper ready, no active print, heater targets zero, baseline configuration byte hashes unchanged, stored mesh preserved. Do not confuse FIRMWARE_RESTART with installing firmware. If unavailable or incompatible, stop and review recovery options before further changes.

## C1c: controlled functional checks after maintenance

Proceed in order, in person. Each command is deliberate, not a batch of unattended moves. Review actual loaded settings for safe_z_home, endstop definitions and direction before homing. Keep physical power cutoff accessible.

1. Verify ambient temperatures, then emergency stop M112 and deliberate recovery; verify heaters remain off. Perform a brief individually supervised low-temperature heater response test (50 C targets individually, return each to zero and verify cooling); thermal tuning belongs to C2. No heating if wiring or temperature sensor observations fail.
2. Check X/Y endstops with QUERY_ENDSTOPS released and individually actuated, expecting open then TRIGGERED. BLTouch separate: with ample stationary clearance check pin_down, pin_up, then pin_down, touch_mode, QUERY_PROBE open and gently actuate pin to verify TRIGGERED; retract and stop on unexpected behavior. Do not alter sensor mode or wiring just to make a test pass.
3. With axes clear of ends and bed, use STEPPER_BUZZ for X, Y and shared Z individually, observing direction, approximate 1 mm displacement and return; both Z screws must move together without binding. No gantry synchronization macro. Inspect extruder feed path and unloaded mechanism; actual filament movement waits for appropriate supervised hotend temperature in C2 if not already verified; never force cold extrusion or disable temperature protection.
4. Only after endstops, direction, probe mount and trigger checks pass, home deliberately using confirmed safe homing coordinates and clearance. Verify probe stops descent with a safe controlled trigger check before letting it approach the bed (per pinned BLTouch guide). Keep hands clear of moving mechanisms and power cutoff accessible. Stop on wrong motion, probe alarm, non-stopping descent or collision risk.
5. Check limited XY travel and probe reach using the staged method above. Preserve existing mesh and per-print mesh routine; no BED_MESH_CALIBRATE, SAVE_CONFIG, PID tuning, rotation-distance, PA, limits or slicer adjustments in C1. Actual thermal/probe calibration is C2.

## Exit

C1 complete when cold/electrical inspection, firmware disposition, basic functional motion/endstop/probe/temperature checks and safe travel disposition are recorded, with any residual items explicitly accepted or deferred. C2 may not proceed while a safety-critical check fails or required probe travel is unresolved. Gantry repair, optional upgrades, profile repair and broad inventory remain deferred. Record only sanitized results in the repo; private observation sheet and selected diagnostic evidence go into one ZIP per review using existing tools/package_evidence.py. Keep B1 tag immutable.

## Pinned references

- [Klipper configuration checks](https://github.com/Klipper3d/klipper/blob/f7e0207c4e82c1961476874aad070b1dfc76667e/docs/Config_checks.md)
- [BLTouch initial tests](https://github.com/Klipper3d/klipper/blob/f7e0207c4e82c1961476874aad070b1dfc76667e/docs/BLTouch.md)
- [SKR Mini E3 V3.0 build/flash notes](https://github.com/Klipper3d/klipper/blob/f7e0207c4e82c1961476874aad070b1dfc76667e/config/generic-bigtreetech-skr-mini-e3-v3.0.cfg)
- [Klipper FAQ](https://www.klipper3d.org/FAQ.html)
