# Roadmap

| ID | Scope | Acceptance gate |
|---|---|---|
| P0 | Repository architecture | Initial structure and handoff reviewed |
| I1 | Capture as-found software state | Read-only capture from host and slicer workstation; hashes and coverage recorded |
| I2 | Hardware inventory | Factory, installed, spare and planned hardware separated; unknowns explicit |
| I3 | Reference collection | Exact factory revision and version-pinned upstream references documented |
| I4 | Settings inventory | Stored, resolved and runtime settings cataloged with origins and units |
| A1 | Ownership and precedence | Rules verified against installed versions and actual G-code |
| A2 | Static audit | Reproducible cross-config comparison with source locations |
| A3 | Job evidence | G-code, resolved profiles, runtime observations and provenance correlated |
| B1 | Baseline acceptance | Reviewed evidence and tagged as-found baseline |
| C1 | Mechanical and basic machine checks | Physical and electrical checks, axis/extruder verification |
| C2 | Thermal and build surface | Temperature control, tramming, probe, Z offset and mesh |
| C3 | Motion characterization | Resonance, shaping and measured motion limits |
| C4 | Filament calibration | Temperature, flow, pressure advance, retraction and volumetric flow |
| C5 | Print quality | Geometry, tolerances, cooling and feature quality |
| V1 | Validation | Repeatable reference prints and accepted configuration |
| R1 | Recovery and expansion | Recovery instructions and reusable new-printer template |

Calibration starts only after the as-found baseline is accepted. Procedure order remains subject to hardware verification.
