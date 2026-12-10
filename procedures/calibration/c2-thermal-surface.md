# C2: thermal and build-surface calibration (CR-10)

Starting point: accepted C1, main 0bea0ab3e3e74625167930fcd7038e7feee1ca0d. B1 tag cr10-as-found-2026-12-09 remains immutable. All operations are supervised at the machine using Mainsail. No firmware/software upgrades, gantry repair, geometry edits, rotation-distance changes, pressure advance, flow or motion tuning. Retain the slicer's per-print full mesh.

## C2a: preservation and readiness

On FW run tools/capture_c2.sh with explicit SSH target, private run name and before stage (see below). This is read-only on the printer. It checks ready/idle, no active or paused job, zero heater targets, no pending SAVE_CONFIG, and captures the config directory with the existing hash-verifiable archive helper. Review the settings and any unexpected state before proceeding. Keep the original archive and all stages private; it is a configuration content backup, not a full system or symlink-topology restore image. No automatic restore. Retain previous B1 and C1 evidence.

Verify build surface secure, clean, unobstructed; nozzle/probe secure; no obvious wiring damage, skew or binding since C1. Do not continue if anything safety-critical fails. Remain at the printer with physical power cutoff accessible. Use Mainsail emergency stop or physical cutoff if motion, temperature or wiring becomes unsafe; do not bypass protections. No unattended heating or moves. Confirm filament/material appropriate for the selected temperatures and normal hotend cooling fan operation.

## Configuration ownership (verified during C2)

On this CR-10, heater PID and BLTouch z_offset are defined in SKR-mini-E3-V3.0-klipper.cfg. SAVE_CONFIG rejects those pending values as conflicts with included values. For these calibrations, record the successful console results, turn heaters off, manually edit only the existing coefficients or z_offset in the owning included file in Mainsail, and Save & Restart. Preserve prior values in the private backup (comments optional). Verify loaded values and no pending changes. Do not duplicate sections or move configuration ownership. The default mesh is owned by printer.cfg autosave and normal SAVE_CONFIG works for it. This machine-specific workflow supersedes generic SAVE_CONFIG instructions below for PID and Z offset. Do not automatically save or discard unrelated pending values.

## C2b: thermal control

The captured baseline PLA+ job used 210 C nozzle and 60 C bed; use those targets if this material and hardware remain appropriate. Keep nozzle away from bed; remove any hanging filament safely. Part cooling fan off for a consistent initial tune, normal hotend heatsink fan functioning. Run these separately in Mainsail console; wait for each to complete, check the temperature graph and copy each PID result to observations. Never issue both simultaneously.

    PID_CALIBRATE HEATER=extruder TARGET=210
    PID_CALIBRATE HEATER=heater_bed TARGET=60

If either fails or temperature behaves abnormally, turn heaters off, do not save an incomplete or suspect result, review before continuing. After both succeed, TURN_OFF_HEATERS; confirm zero targets and that only intended heater changes are pending (fresh C2a baseline, no intervening unrelated calibration). SAVE_CONFIG once, expect restart and loss of homing. Verify ready and reheat individually or together to 210/60 using Mainsail. Observe settled temperatures for about two minutes; practical initial criterion each within +/-2 C of target without sustained oscillation or fault. Record actual observed behavior; do not treat PID tune oscillations as steady-state instability. Turn heaters off and capture thermal stage when idle/ready/no pending changes. Compare control mode and PID coefficients with before; investigate other changes. If bed originally watermark, conversion to PID is a deliberate change only if tuning succeeds; review recorded control mode.

## C2c: basic extrusion

With appropriate filament loaded and nozzle clear of the bed, heat to 210 C (or documented material-appropriate operating temperature). Confirm extruder can_extrude / Mainsail controls enabled. Use Mainsail extrude 20 mm slowly (2 mm/s or 120 mm/min); observe correct direction, smooth feed, continuous extrusion, no skipping, clicking or grinding. Optionally mark filament upstream and measure the approximate feed; this is a basic function check, not precise rotation-distance or flow calibration. Do not force cold extrusion. Clean hanging filament safely, turn off hotend and record results. If feed is faulty, stop and investigate rather than changing rotation distance. No SAVE_CONFIG.

## C2d: manual bed tramming

Use a stable surface condition: bed 60 C, nozzle clean and cooled/off for the paper test, bed allowed to settle several minutes; record actual temperatures. Retain the existing probe XY offsets and travel geometry. Home under observation, then BED_MESH_CLEAR so old compensation cannot affect the procedure. Keep Z motors engaged during adjustments; if they idle out or the gantry changes, rehome and review. Do not synchronize/stall the shared-Z screws or add gantry blocks.

If a suitable existing bed_screws section exists, confirm the configured nozzle coordinates and safe approach before BED_SCREWS_ADJUST; it can move down to Z=0, so do not use it blindly. Follow ADJUSTED/ACCEPT, ABORT if needed. Alternatively use existing verified screws_tilt_adjust coordinates if present (then manually turn knobs per result). Do not invent a screw map or add a new config section just for this pass. Otherwise use Mainsail jogs: raise nozzle to visibly clear Z (about 5-10 mm where safe) before each XY move, position above each actual screw/nearby usable surface, approach cautiously in small Z increments with paper, use a common fixed nozzle height, adjust bed knobs to similar paper drag at each corner. Never travel sideways at paper-test height. Check all corners again, repeat a pass only if needed. Keep spring preload and clearances reasonable. Rehome after screw changes. Record method and final corner observations. No config save for physical screw adjustments.

## C2e: probe repeatability

Maintain same bed/nozzle temperature condition as tramming. Rehome if necessary, clear old mesh, verify no active manual probe or live Z adjustment. At a safe near-center position (nozzle X150/Y150 is the previously accepted homing location; probe X106/Y144), run PROBE_ACCURACY SAMPLES=10 with configured speed/retract distance. Record all reported summary statistics, especially range and standard deviation. Practical gate: range <=0.025 mm, no faults. If failed, inspect probe and mount, repeat once under consistent conditions if warranted; do not proceed to offset or mesh with unreliable probe. No automatic changes to speed/samples.

## C2f: probe Z offset

After tramming and acceptable repeatability, keep bed at same settled temperature, nozzle clean/cool. No previous mesh or live G-code Z offset active. From homed, near-center position, run PROBE_CALIBRATE. Confirm the probe triggers, lifts and nozzle moves over the actual probe point; ABORT if wrong. Use Mainsail manual probe controls or TESTZ commands to approach in small steps, paper drag, then ACCEPT. Record reported z_offset, compare to before; investigate implausible changes or unsafe approach. TURN_OFF_HEATERS after ACCEPT, verify only intended BLTouch z_offset pending, then SAVE_CONFIG. Expect restart. Verify ready and saved offset, capture offset stage with heaters off. Rehome before further motion. No additional babystep applied to stored offset in this stage.

## C2g: full bed mesh

Restore the same settled bed/nozzle condition, home, clear old mesh and run BED_MESH_CALIBRATE PROFILE=default, under observation. Existing 5x5 probe bounds (10,10) to (275,302), nozzle far corner X319/Y308 at configured limits, verified accessible in C1; stop if any obstruction or gantry change. No travel expansion, adaptive mesh or new geometry. Confirm 25 points, complete and finite, visual surface plausible; record minimum, maximum, range and relevant observations. Prior saved mesh range 0.5375 mm is context only, not a target or proof of drift. No arbitrary flatness threshold; if large tilt/irregularity remains, review before saving or printing. Preserve former default profile in before archive. TURN_OFF_HEATERS, confirm only intended mesh update pending and SAVE_CONFIG; verify ready, pending false, saved default profile exists. It may not be active after restart; no need to load it merely for evidence. Existing slicer start code still builds a full mesh after heating to print conditions. First-layer quality and any temperature-related offset refinement belong to supervised print validation; the warm-bed/cool-nozzle paper procedure does not prove hot-nozzle first-layer accuracy.

## C2h: final review

Capture after stage with targets zero, ready and no pending save. Review before/thermal/offset/after resolved and explicit setting deltas, archive verification, and observation sheet; intended settings changes only heater control/PID, BLTouch z_offset, saved default mesh. Review incidental SAVE_CONFIG generated backups/formatting separately; no unrelated edits. Record old/new coefficients, offset, mesh range and physical changes; retain prior bytes, raw console output and archive private. No gantry alignment repair or slicer changes. C2 accepted only when physical observations and saved settings agree; first-layer print and longer-term alignment not claimed. Package one private ZIP for review with tools/package_evidence.py from root, using explicit paths; thunar Downloads on FW. If interrupted, preserve all completed stages and record pending/failed items; never automatically save or restart to clear pending state.

## FW capture usage

Run from the clean feature branch checkout. Example:

    bash tools/capture_c2.sh biqu@PRINTER_HOST c2-20261209T220000Z before

Reuse the exact same host and run name for thermal, offset and after. Each stage uses two read-only SSH requests over a reused ControlMaster (30 minute idle persistence). Existing SSH trust and password authentication are retained; no sudo. To close when done:

    ssh -O exit -o ControlPath="$HOME/.ssh/cr10-c2-%C" biqu@PRINTER_HOST

Capture is deliberately limited to config files and relevant Moonraker status; it does not send G-code or gather a new inventory. A failed stage is retained; choose a new private run or inspect/rename the failed stage before retrying, never overwrite evidence.

## Pinned references

- [Config checks / PID](https://github.com/Klipper3d/klipper/blob/f7e0207c4e82c1961476874aad070b1dfc76667e/docs/Config_checks.md)
- [Manual leveling](https://github.com/Klipper3d/klipper/blob/f7e0207c4e82c1961476874aad070b1dfc76667e/docs/Manual_Level.md)
- [Probe calibration and repeatability](https://github.com/Klipper3d/klipper/blob/f7e0207c4e82c1961476874aad070b1dfc76667e/docs/Probe_Calibrate.md)
- [Bed mesh](https://github.com/Klipper3d/klipper/blob/f7e0207c4e82c1961476874aad070b1dfc76667e/docs/Bed_Mesh.md)
