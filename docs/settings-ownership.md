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
