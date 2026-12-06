# Galaxy S7 Edge ÔÇö 32 GB FAT32 recovery guard

Recovery date: 2026-11-22. Card UUID: B076-CB73, Android sdfat fs=vfat:32.

## Limits
- FAT32 has a 4 GiB minus one byte per-file maximum, regardless of free volume space.
- Existing observatory.db was about 2.9 GiB; host-telemetry.db about 2.1 GiB at restore.
- The monitor now publishes diagnostics.fat32FileGuard and the S7 frontend warns with 1.5 GiB remaining, and marks critical below 256 MiB.
- This is an early warning, not automatic archiving or a guarantee against reaching the file limit.
- No automatic deletion, retention truncation, formatting or forced SQLite repair is performed.

## Recovery evidence
- Original SQLite copies preserved under the user PC backup directory with matching source/backup SHA-256 and successful PRAGMA quick_check(1).
- Old per-card Termux symlink repaired. Data and code restored to the new Android scoped SD path.
- Huawei credentials are intentionally stored separately from shared SD storage if reintroduced; the main panel works without router authentication.
- Private document vault must stay outside the public /sites/valt route unless authentication and user consent are configured.

## Required long-term resolution
- Implement lossless chunked/partitioned historical archives with read-through queries, or provision a suitable larger filesystem/device.
- Validate every archive and its query compatibility before reducing the active DB.
- Verify Termux:Boot and USB-only CPU agent after every reboot.

This note does not assert one-year historical retention is feasible uncompressed on a 32 GB FAT32 card.

## Vault recovery access

Configure FNO_VAULT_ROOT only for the dedicated private document directory. Vault requests require a loopback peer and loopback Host, unlike LAN telemetry. Use the existing authenticated SSH local-forward workflow. Do not expose this route through a public or LAN reverse proxy. Keep the Vault offline until both access checks and the data root are validated on-device.

## Offline capacity preflight

Use the existing tools/s7_preflight.py with --router-db and --host-db pointing at the existing databases, --fat32 and --skip-api when the HTTP service is offline. The explicit FAT32 mode checks each database and WAL, rollback journal and SHM file independently, with warning below 1536 MiB and failure below 256 MiB remaining. It does not scan historical payloads, change retention, vacuum, migrate or delete files. A successful preflight is not a partitioning solution or an integrity certification.
