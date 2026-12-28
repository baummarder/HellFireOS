# Build Infrastructure — Workspace, Isolation, Reproducibility

Describes the *actual* current setup (verified 2026-12-28) and the
proposed separation as Android/rootfs work begins. Large trees are
**not** downloaded in this phase.

## Current permanent workspace (outside the repo)

```
~/Development/HellFire/
├── sources/linux-6.6/          kernel tree (v6.6, tarball SHA-256 pinned in build-kernel.sh)
├── builds/
│   ├── baseline/               multi_v7 config + objects (1.4M, config-only so far)
│   ├── bueller/                Bueller zImage build output (609M, archived)
│   └── bueller-dtb/            DTB build output (2.7M, archived)
├── artifacts/{kernels,dtbs}/   bueller-zImage (12,222,976 B), bueller.dtb (34,037 B)
├── firmware/{original,extracted,converted,analysis,metadata}/
│                                 Amazon original (immutable, chmod 444) + provenance README/JSON
├── downloads/                  linux-6.6.tar.xz, bc-1.07.1.tar.gz, bueller_rob_defconfig
├── logs/                       build logs (17 files incl. all build attempts)
├── android/                    reserved (empty): future HellFireOS tree root
└── rootfs/                     reserved (empty): future HellFireCFW rootfs work
```

Legacy mirror `/tmp/opencode/hellfireos/` (4.2G) retained until an
explicitly-confirmed cleanup; script auto-detects both layouts
(`scripts/build-kernel.sh <workdir> <tag> paths|baseline|bueller|dtb|bueller-dtb`,
`$HELLFIRE_DEV_ROOT` override). Copied `O=` build dirs are archives:
start fresh (`rm -rf builds/<mode>`) before rebuilding from a copy.

## Separation design (proposed, as projects grow)

| Concern | Location | Rule |
| --- | --- | --- |
| Shared kernel source | `sources/linux-<ver>/` | one pinned tree; no per-project forks without a recorded reason |
| HellFireOS Android env | `android/` (future: `android/src`, `android/out`) | separate toolchain/host deps from kernel builds; never mixed into `sources/` |
| HellFireCFW rootfs env | `rootfs/` (future: debootstrap/mmdebstrap workdirs) | distro tooling isolated; rootfs artifacts are *outputs*, not sources |
| Build outputs | `builds/<profile>/`, `artifacts/` | predictable names (below); outputs never committed |
| Downloads | `downloads/` | every file hash-recorded before use |
| Firmware originals | `firmware/original/` | immutable, proprietary, **never in git**; provenance README+JSON alongside |
| Logs | `logs/` | one file per build attempt, named by mode+date |

## Pinning, checksums, naming

- Kernel tarball: SHA-256 pinned for v6.6 in `build-kernel.sh`
  (verified at download/extract time); other tags must pin before use.
- Firmware: SHA-256+MD5 in `firmware/README.md` + per-package JSON
  (recorded at acquisition, re-verified after copies).
- Artifacts: `artifacts/kernels/<project>-zImage`,
  `artifacts/dtbs/qcom-apq8064-<board>.dtb`; config files committed in
  repo (`configs/`), outputs never.
- Logs: `logs/<mode>-build[ N].log` with the exact command in the
  build doc; failures recorded with exit codes (Phase-1 rebuild history
  is the standing example of why).

## Reproducibility requirements & honest gaps

- Verified: same inputs → byte-identical DTB across rebuilds (hash
  `d16c9138…` twice); zImage builds reproducible modulo config.
- Known host sensitivities (documented in bring-up doc): `bc(1)`
  presence, OpenSSL-3-vs-4 `extract-cert` linking. The script checks
  tools and fails loudly with named prerequisites.
- Open: clean-environment rerun of the committed script from scratch
  (fresh host/container) — scheduled, not yet done; kernel timestamps
  make bit-identical zImages across hosts an explicit non-goal until
  `KBUILD_BUILD_TIMESTAMP` policy is set.

## Storage management

Workspace 4.2G (sources 1.6G, firmware 1.9G, builds 0.6G, downloads
135M). `/tmp` duplicate another 4.2G pending confirmed cleanup.
Rules: no duplicate tarballs (one `downloads/`), no build outputs in
repo, firmware originals single-copy + read-only, logs capped by
rotating (never silently deleting build-failure evidence).

## Proprietary separation (hard rule)

Distributable project files (docs, scripts, configs, DTS skeleton,
open-source code) live in the Git repo. Proprietary firmware/blobs live
only in `firmware/` (outside git) with provenance; builds that need
blobs reference them by absolute path at packaging time. This mirrors
the LineageOS extract-files model and keeps the public repo clean.

## Sources

Measured workspace state 2026-12-28 (`du`, hashes — see Phase-2/3
reports in git history of this repo's docs); `scripts/build-kernel.sh`
(header documents modes/paths); firmware provenance files in workspace.
