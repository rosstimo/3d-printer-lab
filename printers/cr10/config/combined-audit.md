# Combined I4 evidence review and initial A1-A3 audit

2026-12-09. Review of private I4a package cr10-i4a-20261209T201833Z.zip (72a5282f4c13620473f03a5c33d212583958b046) and combined package cr10-i4-combined-20261209T202225Z.zip (406a06dd23dddad383ff229cef3707461b31e995). Both ZIP CRCs, exact manifest membership, every member SHA-256 and size independently verified. Clean FW status recorded. All 11 tests passed on FW. All 868 standalone snapshot rows match combined snapshot rows by identity, value and source pointer; JSON and CSV counts and values independently agree (868 and 39090 respectively). No raw evidence redistributed.

## I4 review

- Klipper 157 explicit options/35 sections; 359 resolved/38; 132 runtime/41. Moonraker 47 explicit/13, 173 resolved/28.
- Stored 573 entries; 36521 stored Orca profile entries, 598 candidate overlay entries, 530 job config entries. 8545 indexed profile files (818 FW, 7727 package reference); file count is not unique profile count.
- Eight active-user roots: four candidate chain ends, two missing parents, two ambiguous parents. Three baseline cube roots (CR-10, 0.20mm TimR, eSUN PLA+ GREY - CR-10) all reach historical local base chain ends. Exact live slicer resolution not proven. Alternative My Generic PLA and PLA TimR missing parent; CR-10-Klipper and 0.20mm Standard @MyKlipper - TimR ambiguous. Preserve alternatives, no automatic repair.
- 418 literal job-to-profile comparisons: 304 literal equal, 114 different representation or value (including scalar/list serialization). Four process differences include ironing_pattern, post_process, small_area_infill_flow_compensation_model, wiping_volumes_extruders; do not infer actual print impact.
- Seven files have unparsed SAVE_CONFIG notice/mesh continuation lines. Active printer.cfg saved mesh points were empty in lexical catalog, but loaded explicit, resolved and runtime saved profiles retain the actual 5x5 grid. Parser corrected to preserve indentation and recognize autosave notice; targeted regression and FW exact grid comparison pending. Original archive unaffected.
- 163 rows had annotated units; unannotated units and unused upstream profile option values not yet exhaustive. Inventory is bounded, not every available software option.

## A1-A3 initial cross-source audit

Source references below use the baseline cube member files/baseline-cube (SHA-256 8375613f70190ab1b64408770ef1cddf5ae380fb3b3656331e40f426f7965c3d), captured post-restart snapshot, and active stored config as indexed in the combined report. Commands in a G-code file show intent, not an execution trace.

| Area | Evidence | Disposition |
|---|---|---|
| Motion | Klipper printer.max_velocity 100 mm/s, max_accel 500 mm/s^2; toolhead runtime agrees. Cube travel_speed 150 (line 8631), emit_machine_limits_to_gcode 0 (8230); no M204 or SET_VELOCITY_LIMIT | Reconcile slicer estimator and requested speeds with actual firmware constraints; no change until baseline |
| Retraction | Cube length 2 (8505), speed 60 (8507), deretraction 40 (8218), use_firmware_retraction 0 (8648); Klipper resolved extruder.max_extrude_only_velocity 26.608 mm/s | Slicer-owned explicit E moves; firmware extrude-only constraint may reduce requested speed |
| Pressure advance | Startup/resolved and post-restart runtime 0; cube line 96 sets 0.569; footer lines 8237 and 8464; prior retained runtime 0.569 | Job override documented, not calibration validation |
| Geometry | Orca polygon 300x300 (8473), height 400 (8474); Klipper resolved X 0..319, Y 0..308, Z -10..400 | Distinct printable area and travel bounds; do not copy travel maxima into slicer |
| Nozzle and flow | Cube nozzle 0.4 (8428), filament flow ratio 1.035 (8268), max volumetric speed 9 (8273) | Nozzle agrees with config; slicer flow settings require later calibration |
| Start sequence | Lines 74-82 set absolute XYZ/relative E, targets 210/60, wait, home, mesh default, home again; line 96 PA | Existing full mesh per print is intentional operator workaround; gantry repair deferred |
| End sequence | Lines 8143-8146 bed/hotend off, fan off, disable X/Y/E | Leaves Z out of explicit disable command; no claim about eventual idle timeout or mechanical alignment |
| Saved bed mesh | Resolved profile default has 25 points; min -0.0025, max 0.535, range 0.5375 mm; runtime active profile empty post-restart | Saved not active; single mesh does not establish repeatability or gantry drift |
| Active includes | printer.cfg includes mainsail.cfg and SKR-mini-E3-V3.0-klipper.cfg | Other stored add-on macros not necessarily active |
| Timing | Prior audit: slicer estimate 27m21s, retained print duration 2085.578 s, total 2754.561 s | Estimator reconciliation later; no single-cause attribution |

No calibration, firmware flash, heating, motion or config changes. No publication of full raw catalog. This is a bounded audit, not completion of all A1-A3 rules or B1 acceptance. Next: rerun combined collector with parser fix, compare stored active mesh numerically with loaded resolved grid, confirm counts and issues. Review remaining high-value discrepancies together.

## Corrected inventory verification (2026-12-09)

Private review ZIP cr10-i4-review-20261209T202637Z.zip SHA-256 83f6db9efa8b43a1f0f20089a912c3f45e8d09c96c8e39da668e428b130a321c at tested commit a97c3e6a183c41337a7ba7d51685f6aa5cb8e615. All 12 tests passed. Independent verification: exact manifest membership, six payload sizes/hashes, CRC, 39090 JSON and CSV rows including all CSV metadata fields. Compared with 406a06d combined report, only seven stored_autosave points records (value/end_line) and the issues list changed; 39083 rows and every other top-level field identical. Seven parser issues eliminated, stored active grid independently equals resolved grid numerically (25/25). Historical saved grid range 2.09 mm; current 0.5375 mm (74.28% smaller). Historical snapshots are not a controlled experiment.

Additional practical C1 check: resolved BLTouch offsets X=-44, Y=-6 mm, bed_mesh probe bounds (10,10) to (275,302) mm. Based on pinned Klipper Bed_Mesh documentation (probe-relative coordinates), resulting nozzle XY bounds (54,16) to (319,308) reach exactly the configured X/Y maxima at the far corner. No configured positive travel margin at that corner. Verify physical clearance, usable surface and repeatability during C1/C2; do not alter as-found limits or probe the machine merely to complete this inventory. The configuration does not itself establish unsafe or failed travel. 

Startup motion limits can be changed by runtime commands; pinned Klipper Config_Reference and G-Codes verify SET_VELOCITY_LIMIT/M204 semantics. The baseline job emits neither, and its explicit PA command is present at line 96. Extrude-only velocity and acceleration limits apply to pure-E movements including retractions, not coordinated printing moves. Runtime snapshot is post-restart rather than during this job. These bounded A1-A3 findings are sufficient for a candidate baseline; complete parameter-by-parameter semantics and actual execution trace remain open. See ../snapshots/2026-12-09-baseline-candidate.md.
