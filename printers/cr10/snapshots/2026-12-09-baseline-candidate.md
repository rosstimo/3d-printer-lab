# B1 as-found baseline acceptance record

Date 2026-12-09. Status: operator accepted the bounded scope and documented exceptions on 2026-12-09 after synchronizing the candidate at 3907692f483ae7a5a0d3b4c79920f4d377df7cd9. This is the observed, uncalibrated starting point, not a validated printing configuration, safety certification, or deployable recovery kit.

## Evidence anchors

- [Acquisition record](2026-12-09-acquisition.md): verified private file captures, historical recovery, database inventory and before/after recovery snapshots.
- [Hardware inventory](../hardware/README.md): operator and purchase identification, installed/stock/spare/planned separation; exact production revisions and physical ratings not established.
- [Pinned upstream sources](../reference/upstream-index.md).
- [Combined audit](../config/combined-audit.md) and [settings ownership](../../../docs/settings-ownership.md).
- Latest tested code: a97c3e6a183c41337a7ba7d51685f6aa5cb8e615, clean FW checkout. Private package cr10-i4-review-20261209T202637Z.zip SHA-256 83f6db9efa8b43a1f0f20089a912c3f45e8d09c96c8e39da668e428b130a321c. Twelve tests passed. All six manifest payload members verified, JSON/CSV agree, 39090 records. Compared to previous package: exactly seven corrected saved-mesh records, remaining 39083 identical; seven parser issue records removed. Active saved mesh agrees exactly with 25 resolved grid points.

## Accepted bounded dispositions

| Gate | Accepted scope | Deferred or unproven |
|---|---|---|
| I1 | Verified as-found selected capture and sanitized index | Complete restoration dependency closure, original editable project, synchronized print telemetry, browser storage, flashed binary |
| I2 | Original CR-10 generation and known upgrades; operator/config/purchase evidence | Exact part IDs, physical ratings, dimensions, gantry repair and optional hotend/cooling upgrades |
| I3 | Pinned software and factory-family references | Exact factory production revision; component-specific manuals/licenses as needed |
| I4 | Reproducible selected configuration and job inventory, zero reported parser issues, saved mesh verified | Full include parser equivalence, every available option/unit, exact live Orca inheritance, unindexed host preferences and DB settings |
| A1–A3 | Practical baseline ownership, static and cube-job audit with source locations | Full firmware runtime trace, generalized audit rules for all settings, unused profile repair, estimator validation |
| B1 | Accept documented as-found evidence and mark repository baseline | No implication of mechanical correctness, calibration, deployment or print quality |

## Carry forward into calibration/maintenance

1. C1: basic visual/mechanical and electrical checks; verify accessible travel and the probe's configured reach before changing geometry or mesh. Do not equate old mesh variation with gantry drift. Gantry-specific repair remains deferred by operator.
2. C2: thermal and surface/probe checks; existing full mesh per print preserved for now.
3. C3: reconcile firmware motion limits (100 mm/s, 500 mm/s^2) with slicer requests and estimator, after basic checks.
4. C4: filament flow/temperature, PA 0.569 job override, retraction requests above resolved extrude-only velocity/acceleration constraints; change only following measured evidence.
5. Firmware maintenance: host/MCU version mismatch and two warnings, historical build provenance retained; not proven cause of USB disconnect. Decide maintenance sequencing before further work.
6. Preserve raw evidence privately. Public configuration export and complete recovery procedure are separate work; never commit credentials or raw captures.

## Acceptance action

Operator explicitly accepted the bounded dispositions and deferred items on 2026-12-09. I1g/I2/I3/I4 and A1-A3 are closed within that scope. Integrate through a merge PR preserving history; tag the exact merged main commit cr10-as-found-2026-12-09. The PR and Git tag provide integration evidence. The accepted evidence remains private, and no printer commands or configuration changes are authorized by this acceptance.
