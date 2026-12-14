# Milestones

Updated 2026-12-14. See ROADMAP.md for full project scope.

| ID | Status | Evidence / remaining gate |
|---|---|---|
| P0 | Accepted | Clean checkout 8105e4cf8895603241e4c22901851d23793bc6fa |
| I1a | Accepted | FW and CB1 discovery reviewed |
| I1b | Accepted for selected sources | 865 FW + 36 CB1 + 11 diagnostic files independently verified; 8546 Orca reference files, 1 add-on target verified; historical report 8/8; current build config missing, historical recovered |
| I1c | Accepted for observed snapshots | All six GET requests and 41/41 objects; pre/post restart comparisons verified; ready at 18:04:12 UTC |
| I1d | Preliminary audit accepted | Cube profile IDs, PA and mesh commands traced; exact legacy inheritance and complete per-option mapping pending I4 |
| I1e | Accepted with documented exceptions | Eight checkout identities; installed timelapse symlink; firmware version and historical build; flashed binary identity unproven; two firmware warnings |
| I1f | Review complete | Five ZIPs, 9459 captured file entries reverified; coverage and exceptions documented |
| I1g | Accepted, bounded | Operator accepted sanitized acquisition scope and documented exceptions |
| I2 | Accepted, bounded | Original CR-10, stock hotend/fans, purchase history and configuration-derived hardware recorded; exact revisions and unknown physical ratings retained; no photo survey required; gantry repair deferred |
| I3 | Accepted, bounded | Pinned upstream-index.md; five hardware and eleven software source references, specific option and API docs verified; exact factory revision and flashed binary identity unproven; unreviewed licenses for materials not redistributed |
| I4 | Accepted, bounded | 39090 rows, 12/12 tests at a97c3e6; zero reported parser issues, seven mesh rows corrected and 39083 unchanged, 25/25 stored/resolved points agree; exact live inheritance and full unit coverage deferred |
| A1–A3 | Accepted, bounded | Combined audit and pinned Klipper semantics; broader ownership, unused profiles, full execution trace and estimator validation deferred |
| B1 | Accepted and tagged | Merge 53293778abcfebf09fac78cd78ddf09e8e55349d; main/tag independently resolved; FW confirmed tree, ancestry and branch cleanup |
| C1a | Accepted for build preparation | 9/9 operator checks, three evidence hashes verified; ready/standby; pending SAVE_CONFIG must be reviewed before restart |
| C1b | Accepted | Build and SD read-back verified; post-flash eight checks PASS, six evidence members verified, 14 configuration hashes unchanged, host/MCU match and warnings cleared |
| C1c | Accepted | 10/10 basic function and 6/6 homing/travel operator PASS; retain existing mesh geometry; gantry repair deferred |
| C1 | Accepted, bounded | 33/33 checks; completion record 2026-12-09-c1-completion.md; extruder verification at suitable temperature deferred to calibration |
| C2 | Accepted, bounded | All C2a–C2h accepted; see printers/cr10/calibration/2026-12-10-c2-review.md |
| C2a | Accepted | Pre-calibration config preservation and idle/readiness verified |
| C2b | Accepted | Six PID coefficients verified; operator reports temperature stability PASS 2026-12-10 |
| C2c | Accepted, operator observed | Basic extrusion PASS 2026-12-10 |
| C2d–C2g | Accepted, bounded | Operator tramming; probe range 0.005 mm; saved offset 4.400 mm; mesh 25/25, range 0.4250 mm |
| C2h | Accepted | 28 ZIP members, 57 nested config file instances; exactly eight intended option changes; subsequent operator physical checks PASS |
| C3 | Accepted, bounded | Operator approved 2026-12-14; final review 2026-12-14-c3-final-review.md; merged 45662953a0040bd0f13b53501b2bfc05b9b13e47; FW verification and cleanup operator PASS |
| C3a | Accepted, bounded | Before capture and C2 preserved; MPU-6050 integrated over host I2C, five valid sweeps; exported Orca job checked; full inspection checklist and exact live inheritance not established |
| C3b | Accepted, bounded | X 13/13 through 250/5000; Y velocity 5/5 through 250/1500, noise at 200–250; substantial Y lost motion at 150/3000 and above; short-duration net-position checks only |
| C3c | Accepted, bounded | Joint installed fits X EI 89.8 Hz and Y 3HUMP_EI 49.4 Hz; sensor inactive, boot artifacts retained |
| C3d | Accepted, bounded | 17 ZIP payloads, 31 nested files, six explicit intended changes, fourteen resolved explained; C2 unchanged, cube quality improved and mean print duration reduced 9.079%; operator accepted |
| C4 | Active | Focused preservation, feed calibration, material tests and final review |
| C4a | Technical PASS, bounded | 20 payloads, 16 config files byte-identical to C3, 161 explicit/369 resolved options unchanged, native active presets and effective job preserved; 12/12 tests |
| C4b | Next | Supervised slow feed measurement; no changes yet |
| C4c–C4e | Planned | E-only limits, material settings, final evidence |
| C5, V1, R1 | Planned | See ROADMAP.md |

## Supporting checkpoints

- Seven synthetic tests passed at bb61931bc6836d2bc3090325087a2400f1b879a8; single-ZIP packaging smoke test accepted.
- Persistent SQLite backup and inventory independently verified; raw DB private.
- Operator-reported manual power cycle consistent with kernel USB event. Recovery accepted at tested commit 567eda09bbca78131e7b7e3789491064de096fd5. All five preconditions passed; one restart; ready in 6.12 s. Complete startup config and settings unchanged. Temporary PA and mesh reset; saved mesh retained but inactive. See printers/cr10/maintenance/2026-12-09-recovery.md.

Software readiness and acquisition success do not establish physical hardware correctness, calibration validity or calibration readiness beyond the bounded B1 evidence acceptance.
