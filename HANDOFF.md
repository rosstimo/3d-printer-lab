# Handoff

## Current state (2026-12-09)

P0 accepted at 8105e4cf8895603241e4c22901851d23793bc6fa. Working branch feature/software-inventory. I1f bounded acquisition coverage review complete. I1g sanitized acquisition record prepared; operator acceptance of documented exceptions pending. Printer recovered to ready at 18:04:12 UTC after operator-executed guarded FIRMWARE_RESTART. No calibration, flashing or configuration changes authorized. See MILESTONES.md for current gates.

## Accepted evidence

- Initial discovery: FW OrcaSlicer 2.3.1-7, CB1 Klipper/Moonraker/Mainsail and installed add-ons. See printers/cr10/reference/software-versions.md for version provenance.
- Stored config archives: FW 865 files, CB1 36 files; diagnostics 11 files. All 912 files independently hash-verified. Missing current MCU build .config recovered historically; original backup checksum passed on FW. Historical recovery report eight successes; macro target content hashes agree with current. Binaries retained locally, exact flashed binary unproven.
- Orca packaged reference 8546 files independently verified; 7786 profile JSON files parse, exact three legacy parent names not present. Local base presets retained; no substitution with other CR-10 variants. Exact inheritance and per-option origins still pending.
- Persistent database snapshot independently hash-verified and SQLite integrity check passed. Five tables, 27 namespace entries; two complete cube jobs and one cancelled. Raw DB includes authentication material; never publish. Browser-local Mainsail preferences not captured. Timelapse untracked component confirmed installed add-on symlink.
- Seven synthetic tests passed at bb61931bc6836d2bc3090325087a2400f1b879a8. Private review packaging smoke test accepted. Explicit paths only, no automatic newest-file selection or redaction. Use one ZIP in Downloads per checkpoint and open folder with thunar, not xdg-open.

## Runtime and recovery

- Initial shutdown snapshot and readiness recheck preserved, six GET requests and 41 listed objects each. Operator confirms manual power-off/on; kernel USB disconnect and re-enumeration consistent with this. No evidence firmware mismatch caused disconnect.
- Guarded restart report and post-restart snapshot at tested commit 567eda09bbca78131e7b7e3789491064de096fd5 independently verified. Five preconditions passed; one restart; ready after 6.12 seconds; all 41 objects returned. Both heaters target zero, axes unhomed, standby. Full config and settings objects structurally identical across restart (157 explicit entries / 35 sections, 359 resolved entries / 38 sections). See printers/cr10/maintenance/2026-12-09-recovery.md.
- Pressure advance 0.569 retained before restart, 0.0 after; cube G-code line 96 sets filament profile PA. Unsaved mesh lost on restart, saved default profile retained but inactive. Original cube start code generates full mesh. See printers/cr10/config/initial-audit.md.
- Host v0.14.0-8-gf7e0207c, MCU v0.12.0-192-gb7f7b8a3; two deprecated-feature warnings remain. Historical build consistent with reported MCU family and USB; no proof of flashed binary identity. Plan firmware maintenance after baseline acceptance.

## Next steps

1. Review printers/cr10/snapshots/2026-12-09-acquisition.md and accept I1 scope with documented exceptions. All five review ZIP CRC checks and 9459 captured archive entries reverified; historical recovery report 8/8. This is not a deployable restore kit.
2. I2 hardware inventory: follow procedures/inventory/hardware.md, starting with external inspection and operator-known spare/planned parts. Record unknowns explicitly. No powered disassembly.
3. Finalize I1 branch integration separately after review.
4. I3 exact factory references; I4 complete per-option stored/resolved/runtime inventory, historical Orca inheritance and source locations. A1–A3 ownership, static and job audit. B1 acceptance precedes calibration.
5. Maintain current ready state; normal power-off is permitted by operator. Future recovery is a separate deliberate action, not automatic inventory.

## Constraints

Public repository. No credentials, serial identifiers, private network details, raw databases, backups or unreviewed evidence. No unattended deployment, package upgrades, SAVE_CONFIG, heating, homing, motion, calibration or firmware flash during acquisition. Ready is software readiness only; hardware inspection and physical verification remain open.

## I2 purchase-history checkpoint

Operator supplied original CR-10 purchase 2017-12-11 (B0716C9RZG), dual-Z retrofit purchase 2018-03-16 (B0754NNM9G), and BTT kit 2024-05-13 (B0CHMFG9KF). Amazon pages inaccessible; matching third-party kit listing identifies SKR Mini E3 V3.0, BTT Pi V1.2, TFT35 SPI V2.1 and SFS V2.0. Operator confirms Pi and controller in service, TFT connected/unconfigured, sensor disconnected/unconfigured, two lead screws driven together with slight mismatch. Physical revisions pending. Independent Z requested; board has shared Z driver, so architecture evaluation needed. See hardware/purchases.md and hardware/dual-z.md. Operator confirmed right-side retrofit and recurring right-high gantry after tall prints; manual adjustment and bed tramming explain full per-print mesh. Candidate mechanical hard-stop synchronization with shared driver documented, including top versus bottom stops, reduced current, bounded movement, rehoming and mechanical characterization before implementation. No macro or hardware design approved. I2 still open; no configuration or hardware changes.

## Practical Z alignment scope

Operator prefers a simple repair appropriate to an older printer. Drift accumulates across prints, not visibly during printing. Defer full-height characterization unless simple solution fails. Candidate paired stops and short reduced-current alignment routine, restore current and rehome; compare three post-alignment meshes and mesh after one or two prints. Inspect contact geometry and clearance first. No replacement board purchase or elaborate qualification campaign required. Keep remaining project work proportional to practical benefit.

## Thread boundary (2026-12-09)

Operator requests deferring the Z alignment problem and reviewing project progress before starting a fresh thread. Keep both mechanical stops and independent-driver alternatives in the planned inventory, not active tasks. Simple three-mesh/one-or-two-print acceptance plan preserved in printers/cr10/hardware/dual-z.md. No hardware purchase, stall macro, block installation or calibration authorized. Next thread should focus on finishing I2 hardware inventory (photos, remaining installed components, stock evidence, spares and planned items), then I3/I4 as appropriate. First synchronize clean FW checkout to latest feature/software-inventory; I1g operator acceptance of bounded exceptions and branch integration still outstanding. Do not repeat acquisition unless a specific missing source matters. Seven tests last accepted at bb61931bc6836d2bc3090325087a2400f1b879a8; later documentation commits do not imply fresh test execution. Use a single ZIP per review and thunar explicitly. Prefer practical repair and calibration checks, not lengthy qualification campaigns.

## I2/I3 continuation (2026-12-09)

FW operator checkpoint eb52bb53061d3b34b9bc0e730f441da5e887cb24 verified; GitHub branch was identical. Preliminary I3 index added at printers/cr10/reference/upstream-index.md with five hardware and nine software repository snapshots resolved to full commits. These are candidate factory/installed-model references, not verified physical revisions. No upstream files copied. I2 next action: external photos and operator-known hotend/extruder/nozzle/build surface, other modifications, spares and planned parts. Unknowns acceptable; do not disassemble merely for labels. I1g still awaits operator acceptance of documented exceptions. Gantry repair remains deferred. Documentation-only changes, no new test execution or printer intervention.

## I2 scope clarification (2026-12-09)

Operator identifies original 2017-generation CR-10, no identification labels; photo survey not useful and not required. Use existing Amazon ASIN purchase evidence and captured configuration instead of disassembly. Hotend and fans confirmed stock, optional future upgrade recorded. Nominal 300 x 300 x 400 mm print volume matches captured Orca profile; exact physical dimensions and production revision remain unverified. Config-derived nozzle, filament diameter, driver, extrusion/Z geometry, sensor types, heater limits and fan functions recorded separately from physical ratings, from captured Moonraker configfile snapshot. Remaining unknowns acceptable; no new printer acquisition required. I2 inventory ready for bounded review; I1g and I3 remain open. Gantry repair deferred.

## I3/I4 checkpoint (2026-12-09)

FW synchronized at 0e1dab4f8c0d15fb0c6c1c5fe28fb4ad5e846559. I3 bounded reference collection ready for review: add-on origin from captured Moonraker update manager and full historical MCU source hash resolved; specific Klipper, Moonraker and Orca source files verified; core license notices checked. Exact factory revision and flashed binary identity remain unproven. No reference files redistributed. I4a started with tools/catalog_snapshot.py; reads existing hash-identified Moonraker snapshot and produces private JSON/CSV catalog of loaded explicit, resolved and point-in-time runtime fields with source pointers. Units, disk source lines, Orca inheritance and G-code mapping pending; no live printer action. Next FW test uses previously verified post-restart snapshot SHA-256 cd71cb3c1c9e017d0611ebd8d082b5677db68476a583a4e1b34d4b4993e311d5; expected Klipper 157 explicit options/35 sections and 359 resolved options/38 sections. Review one private ZIP containing catalog.json and catalog.csv. New catalog tool not yet tested on FW. I1g and I2 bounded inventory acceptance remain pending; I3 ready for bounded review. Gantry repair deferred.

## I4 combined offline review (2026-12-09)

Operator requested batching to reduce interactive testing. tools/catalog_inventory.py combines I4a snapshot catalog with I4b stored CFG/CONF lexical inventory and include candidates, I4c captured Orca profile index and exact-name historical overlay candidates, I4d captured G-code footer settings and non-motion commands plus exact-name profile matches and literal comparisons, and partial I4e unified rows/CSV and reviewed Klipper units. All five inputs selected by previously verified SHA-256; identical copies reported, no newest-file guessing, no live access. Four new synthetic tests in tools/test_catalog_inventory.py, including an offline archive fixture. Run full unittest discovery on FW and the combined catalog once; package inventory.json, inventory.csv, summary.json, tests.log and catalog.log in one private ZIP. Do not commit output. Implementation not yet tested on FW. No claim of exact Orca runtime inheritance, full disk parser/include precedence, every unit or executed job commands; these are review gates, not silent assumptions. I1g, I2 and I3 bounded acceptance still pending; no calibration or gantry repair.

## Combined evidence reviewed (2026-12-09)

Both I4 review ZIPs independently verified, all 11 FW tests passed at 406a06dd23dddad383ff229cef3707461b31e995. 39090 combined rows and 868 standalone snapshot rows; CSV values agree and snapshot rows match. All three baseline cube profile candidate chains end at local historical bases; four alternative roots unresolved. Found lexical SAVE_CONFIG mesh continuation defect (seven files); original captured bytes and loaded/resolved mesh intact. Parser fix and targeted regression committed, FW rerun pending. See printers/cr10/config/combined-audit.md for A1-A3 initial findings and bounded limitations. Next single ZIP: combined rerun, test log and exact active stored versus loaded resolved 5x5 grid check. No new acquisition or printer action. I1g/I2/I3 bounded acceptance still pending; no B1/calibration.

## I4 correction accepted technically; B1 candidate ready (2026-12-09)

FW tested clean a97c3e6a183c41337a7ba7d51685f6aa5cb8e615; 12/12 tests passed, review ZIP independently verified (SHA-256 83f6db9efa8b43a1f0f20089a912c3f45e8d09c96c8e39da668e428b130a321c). All 39090 JSON/CSV rows agree, only seven stored mesh records corrected versus previous report; 39083 unchanged, zero parser issues, stored active grid matches all 25 resolved points. Historical mesh range 2.09 mm vs 0.5375 mm current. Pinned Klipper semantics reviewed; probe-offset/mesh maximum reaches configured nozzle travel X319/Y308 exactly; clearance check deferred to C1/C2. No further routine acquisition or inventory tests needed for bounded baseline. B1 candidate: printers/cr10/snapshots/2026-12-09-baseline-candidate.md. Operator must explicitly accept bounded I1g/I2/I3/I4/A1-A3 dispositions before closing gates and merging/tagging B1. No merge, tag or printer intervention yet. Gantry repair deferred. Remaining work after acceptance: basic mechanical/electrical checks and maintenance sequencing, then thermal/probe/motion/filament calibration as appropriate. This is not a complete deployable restore kit.
