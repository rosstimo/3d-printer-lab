# Milestones

| ID | Status | Evidence |
|---|---|---|
| P0 | Accepted 2026-12-09 | Clean workstation checkout at 8105e4cf8895603241e4c22901851d23793bc6fa |
| I1a | Accepted for initial discovery | Both discovery runs completed; second pair reviewed |
| I1b | Initial and packaged captures accepted; historical supplement pending | FW 865, CB1 36, Orca reference 8546 captured files; one missing current MCU build file; archive reports PASS. Original backup checksum PASS; selective recovery interrupted by non-regular member |
| I1c | Accepted for listed-object snapshot only | Six tests passed; six GET requests, 41 objects, no missing objects; snapshot SHA verified; shutdown state and pending calibration recorded |
| I1d | Planned | Profile resolution and G-code comparison |
| I1e | In progress | Runtime host/MCU versions and historical build config reviewed; archive-only link recovery tests pending |
| I1f–I1g | Planned | Coverage and sanitized baseline; printer readiness unresolved |
| I2–R1 | Planned | See ROADMAP.md |

A successful acquisition does not establish an accepted printer baseline.

## Review checkpoint, 2026-12-09

I1b historical recovery report complete (8/8); independent verification of 912 archived files passed. I1d initial print-specific ownership audit complete, full inheritance pending. I1e firmware and shutdown provenance partial; kernel diagnostics and add-on versions pending. See printers/cr10/config/initial-audit.md. Review packaging tool implemented, smoke test pending.

## Provenance checkpoint, 2026-12-09

Seven tests passed at bb61931bc6836d2bc3090325087a2400f1b879a8. Single review ZIP independently verified; packaging smoke test accepted. I1e checkout provenance captured for eight repos; kernel evidence confirms USB disconnect and later same-device re-enumeration. Physical cause and operational readiness remain unresolved. Persistent database and complete profile resolution pending.

## Persistent settings checkpoint, 2026-12-09

I1b reference acquisition independently verified (8546 files), add-on symlink target captured (1 file), and consistent SQLite snapshot verified against inventory hash. I1e installed add-on exception explained; operator reports normal manual printer power-off/on, consistent with USB journal. I1c shutdown snapshot remains preserved; readiness recheck pending. I1d exact three legacy CR-10 parent names absent from 7786 packaged JSON profiles; local historical bases retained, inheritance analysis pending. I1f coverage review and I1g sanitized baseline remain open. No credentials or raw database published.
