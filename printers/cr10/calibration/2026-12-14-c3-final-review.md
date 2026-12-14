# C3 final evidence review (2026-12-14)

Technical review PASS for bounded C3; operator acceptance and history-preserving integration remain pending. No additional physical tests recommended.

## Evidence integrity and configuration

Private cr10-c3-final-20261214-141739.zip SHA-256 922b40d6383ae59c8429d115a2f649afea3369101eecf48b382a3942fbe907d6. Clean feature commit 85cd186e57e2d76c52e8273a9213fdf4b092af9a. Independently verified ZIP CRC, unique exact membership, all 17 payload sizes/hashes, 15 before and 16 after nested config members against archive manifests. Recomputed explicit/resolved changes exactly match supplied report. Final printer ready, standby, Idle, both heater targets zero, no pending save or warnings. No sensor sections loaded.

| Setting | Before | After |
|---|---:|---:|
| max_velocity mm/s |100|150|
| max_accel mm/s² |500|1000|
| shaper_type_x | absent |ei|
| shaper_freq_x Hz | absent |89.8|
| shaper_type_y | absent |3hump_ei|
| shaper_freq_y Hz | absent |49.4|

Exactly six explicit changes. Fourteen resolved changes comprise the two printer limits, ten input_shaper entries (including defaults; Z frequency zero), and derived extruder.max_extrude_only_velocity 26.608108 to 39.912162 mm/s and max_extrude_only_accel 133.040540 to 266.081080 mm/s². The latter two were not explicit edits and may affect retraction timing. Retain for C4 review. Runtime limits agree with startup; SCV5, minimum cruise ratio 0.5, Z10/100 unchanged. All six PID coefficients, BLTouch offset 4.400, saved mesh 25/25 and mesh parameters unchanged. Of 15 original config files, 13 byte-identical; SKR-mini-E3-V3.0-klipper.cfg changed only two motion values, original values commented and whitespace; printer.cfg added four shaper entries and commented IMU include, SAVE_CONFIG block unchanged. One new inactive imu.cfg retained.

All five boot-log payload hashes independently reconstructed and verified, including compiled overlay decoded from base64. Original/current boot differences only enable i2c0 and user overlay c3-i2c0-fastmode; overlay source specifies 400000 Hz on /soc/i2c@5002000. Both original/intermediate backups retained. Physical sensor disconnection not independently established; disabled include verified. Earlier live DT property check was operator reported, bus clock waveform not measured. No broad upgrades.

## Bounded characterization

See C3a, X, Y and Y velocity reviews. Five resonance sweeps, 26 mechanical stages across both axes; X accepted through 250 mm/s at 5000 mm/s², Y through 250 at 1500, noise at 200–250, substantial net loss between 2000 and 3000 at 150. Short-duration net position checks, not continuous rating or proof of zero cancelled steps. Installed joint fits X EI 89.8 Hz, 1.8% modeled remaining vibration, smoothing ceiling 14684; Y 3HUMP_EI 49.4 Hz, 2.0%, ceiling 1489. Selected 150/1000 for practical noise and acceleration margin. Joint fit log retained and matches console. No more stress testing. No complete independent mechanical inspection checklist supplied.

## Orca and verification print

Uploaded 25x25Cube_PLA_28m4s.gcode SHA-256 2c004a68951f9f760b9b3ac7be5b734f759ee124108c5b6350082b70a4cf409b independently matches retained printer file hash. 8692 lines; executable G28, BED_MESH_CALIBRATE PROFILE="default", G28 at 80–82; heaters 210/60, PA 0.569 at 96. No executable M201–M205, SET_VELOCITY_LIMIT or SET_INPUT_SHAPER. Footer CR-10 / 0.20mm TimR / eSUN PLA+ GREY - CR-10; 0.20 mm layer, outer wall 40, travel 150, flow ratio 1.035, volumetric ceiling 9; primary X/Y/Z speed limits 150/150/10 and acceleration 1000/1000/100, extruding 1000. Limit emission 0; inherited travel acceleration 1500 and outer wall acceleration 500 remain but not emitted. Historical G-code identity 8375613f70190ab1b64408770ef1cddf5ae380fb3b3656331e40f426f7965c3d matches retained file hash and prior audit. Exported effective settings verified; post-edit native preset export not captured, exact live inheritance not fully proven; no profile deletion or consolidation. Job history identifies filenames, not hashes at execution time.

| Completed job | File estimate | Print seconds | Total seconds |
|---|---|---:|---:|
|000002 Dec 7|27m21s|2085.489|2772.642|
|000003 Dec 7|27m21s|2085.578|2754.561|
|000004 Dec 11|28m04s|1896.238|2606.801|
|000005 Dec 11|28m04s|1896.120|2313.976|

Mean print duration 2085.534 to 1896.179 seconds, reduction 189.355 s (9.079%); mean total 2763.601 to 2460.389 seconds. All four reported filament usage 2322.65607 mm. Cancelled job excluded. Small observational comparison across C2/C3, not controlled attribution to input shaping or acceleration alone. Operator confirms completion and improved surface quality; comparative photo supplied, residual vertical bands on Y-motion faces finer and less pronounced, strongest near operator-identified negative-Y corners, approximate spacing approaching 2 mm. No root-cause diagnosis. Cube dimensions X25.05/Y24.98/Z25.12 mm, errors +0.05/-0.02/+0.12 mm (+0.20/-0.08/+0.48%). Operator measurements, no before dimensions or repeat metrology. No rotation-distance correction warranted.

## Pending mesh and deferred work

Initial after capture correctly stopped on pending SAVE_CONFIG, only bed_mesh default. Preserved separate status snapshot, operator restarted rather than saving. Pending 25-point mesh min -0.5075, max 0.7125, range 1.220 mm; accepted C2 saved range 0.425. Pronounced X-direction slope consistent with reported gantry drift, not proof of cause or controlled comparison. Final saved 25-point mesh identical to before. Per-print mesh retained; defer gantry repair, residual vertical artifacts, preset consolidation and start/end macro migration. Proceed to C4 extrusion calibration after acceptance and merge. No raw files or private identifiers redistributed.

## Operator acceptance (2026-12-14)

Operator approved full bounded C3 acceptance following the final evidence review. Final package integrity, nested archive members, six explicit and fourteen resolved differences and retained G-code identity rechecked. All C3 gates accepted with the limitations above. No further testing or configuration changes required. Integrate by history-preserving merge; FW must verify integrated content, original baseline tag and clean checkout before branch cleanup. C4 next.
