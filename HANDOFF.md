# Handoff

## Current state

P0 scaffold ready for review. Next: I1, read-only as-found software capture on the printer host and Orca workstation. No machine settings changed or capture performed as part of initialization.

## Prior evidence to recover locally

A pre-restoration host backup with checksum, pre-restore configuration copies, restored Klipper files and an earlier calibration cube G-code exist according to prior project work. Verify existence and hashes on the local systems; do not upload original archives to GitHub.

## Next steps

1. Clone and review the repository.
2. Locate actual host config directories, running service versions, Moonraker endpoint, and Orca installation/profile roots.
3. Implement read-only acquisition with manifest, per-file hashes, missing-source and permission diagnostics.
4. Review all captured contents locally before committing a sanitized inventory or configuration copy.
5. Inventory physical hardware and collect exact-revision references.

## Constraints

Repository is public at initialization. No credentials, local IPs, SSIDs, host backups, API tokens, private paths or unreviewed raw data in Git. Do not restart, home, move, heat, send G-code, or modify configuration during inventory. Do not assume the configuration proves the installed hardware. Preserve raw originals outside Git.
