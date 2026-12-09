# Settings ownership and precedence

Proposed policy, not yet verified against this printer or its installed software versions.

| Parameter | Intended authority | Other inputs to inspect |
|---|---|---|
| Pins, motor current, rotation distance, homing, heater safety | Klipper | Includes, saved configuration, physical hardware |
| Bed geometry, nozzle diameter | Physical hardware; reconcile Klipper and Orca | Travel limits, slicer printable area |
| Velocity, acceleration, cornering | Klipper baseline; Orca feature requests | M204, SET_VELOCITY_LIMIT, macros, runtime overrides |
| Input shaping | Klipper | Runtime commands, calibration state |
| Pressure advance | Explicit policy per filament; Klipper executes | Startup default, SET_PRESSURE_ADVANCE, macros |
| Flow ratio and maximum volumetric flow | Orca filament profile | M221, runtime extrusion multiplier |
| Retraction | Choose slicer-generated E moves or firmware retraction | G10/G11, SET_RETRACTION, custom macros |
| Heater targets and print cooling | Orca filament/process | Start macros, M104/M109/M140/M190, fan commands |
| Z offset and bed mesh | Klipper | Probe calibration, SET_GCODE_OFFSET, mesh commands, start macros |
| Layer height, infill, walls, line width and feature speeds | Orca process | Per-object modifiers, project overrides |
| Start/end sequence | Prefer Klipper macros invoked by Orca | Generated G-code order and parameters |
| Live speed/extrusion factors | Klipper runtime | M220/M221 and operator actions |

Separate physical constraints, startup defaults, slicer assumptions, emitted commands, macro execution, and observed runtime state. Runtime commands can change configured startup motion limits; do not assume these defaults are hard ceilings. A discrepancy may be intentional. Report origin, units, scope, timing, and evidence rather than silently reconciling.

## References to pin during I3/A1

- https://www.klipper3d.org/Config_Reference.html
- https://www.klipper3d.org/G-Codes.html
- https://www.klipper3d.org/Status_Reference.html
- https://moonraker.readthedocs.io/en/latest/external_api/printer/
- https://github.com/OrcaSlicer/OrcaSlicer/wiki

## CR-10 baseline observations (2026-12-09)

The following observations are bounded to the captured configuration and cube G-code, not universal rules for all printers. Verified at pinned Klipper host commit f7e0207c4e82c1961476874aad070b1dfc76667e: [Config_Reference](https://github.com/Klipper3d/klipper/blob/f7e0207c4e82c1961476874aad070b1dfc76667e/docs/Config_Reference.md), [G-Codes](https://github.com/Klipper3d/klipper/blob/f7e0207c4e82c1961476874aad070b1dfc76667e/docs/G-Codes.md), [Status_Reference](https://github.com/Klipper3d/klipper/blob/f7e0207c4e82c1961476874aad070b1dfc76667e/docs/Status_Reference.md), [Bed_Mesh](https://github.com/Klipper3d/klipper/blob/f7e0207c4e82c1961476874aad070b1dfc76667e/docs/Bed_Mesh.md).

- Loaded settings describe startup configuration/defaults, not subsequent live changes. Use runtime objects for observed effective values. Cube emits PA override but no M204 or SET_VELOCITY_LIMIT. Startup velocity and acceleration are runtime-changeable, not immutable safety limits.
- Klipper's extrude-only constraints apply to retraction and pure E motion; Orca owns requested explicit retraction moves for this cube. They are not general limits for coordinated extrusion.
- Bed mesh coordinates refer to probe location; distinguish them from nozzle travel and Orca printable polygon. BED_MESH_CALIBRATE makes a successfully generated mesh active; saved profile existence alone does not prove active compensation. Post-restart active mesh empty.
- This job owns heater targets, cooling and explicit start/end sequence through emitted commands. Future macro ownership is a policy proposal, not the present configuration. The filament profile owns the explicit PA request for this job. No execution trace is implied by command presence.

See [combined audit](../printers/cr10/config/combined-audit.md) for observed values, source lines and deferred checks. Unused historical profile repair, full option ownership and complete runtime precedence remain open.
