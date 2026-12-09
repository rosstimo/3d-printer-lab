# Read-only inventory capture (planned)

## Source groups

Printer host: service versions and state; Klipper config tree and includes; SAVE_CONFIG; MCU build metadata if available; persistent macro variables; Moonraker and Mainsail config; installed versions; relevant logs; configuration and runtime objects exposed via read-only Moonraker requests.

Slicer workstation: actual Orca installation type and version; user printer/filament/process profiles; version-matched system parents; exported profile bundles; selected project and generated G-code where available. Capture resolved settings when supported; otherwise document resolution limitations.

Historical: prior archives and checksums, restoration evidence and earlier print files.

## Safety and acceptance

No service restarts, printer commands, writes to source configuration, heating or motion. Copy to a local private staging directory; record source identifiers, UTC timestamps, SHA-256 hashes, permission failures, missing files and capture limitations. Review credentials and local identifiers before publishing anything. Compare copied-file hashes and verify coverage. Acquisition scripts and actual paths remain to be implemented during I1.
