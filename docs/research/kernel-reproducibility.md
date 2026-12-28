# Kernel Build Reproducibility — Bueller Clean-Build Test

Repeat-build test of the pinned v6.6 Bueller configuration in a fresh
output directory (2026-12-28, host-only). Question: is the build
reproducible from clean inputs, and if the output differs, exactly why?

## Inputs recorded before building

| Input | Value |
| --- | --- |
| Kernel tarball | `linux-6.6.tar.xz` SHA-256 `d926a06c…56d0` (verified by script) |
| Config fragment | `configs/bueller.config` SHA-256 `76fcdb7e…53d4` |
| DTS (repo) | `dts/qcom-apq8064-bueller.dts` SHA-256 `f68ee631…c1c` (srctree copy differs — older comment revision; zImage target does not embed the DTS) |
| Build script | `scripts/build-kernel.sh` (workspace-aware revision with `BUILD_OUT` override) |
| Compiler | clang 23.1.7 / LLD 23.1.7 (host, `LLVM=1`) |
| bc | GNU bc 1.07.1 built locally under `/tmp/opencode/hellfireos/bc-install/` (host lacks distro bc; recorded as environment input) |
| Command | `BUILD_OUT=~/Development/HellFire/builds/reproducibility-bueller PATH=<local-bc>:$PATH scripts/build-kernel.sh ~/Development/HellFire v6.6 bueller` |
| Log | `/home/leander/Development/HellFire/logs/reproducibility-bueller.log` |

## Result

| | Original build (Phase 1/2, build 3) | Clean repeat build |
| --- | --- | --- |
| Exit code | 0 | **0** |
| Output dir | `builds/bueller/` | `builds/reproducibility-bueller/` (fresh) |
| `.config` SHA-256 | `3158a904…4e68` | **`3158a904…4e68` (identical)** |
| Required symbols | ATH6KL_USB/ATL1C/PCIE_QCOM/DRM_MSM `=y` | all `=y` (verified) |
| zImage size | 12,222,976 B | **12,222,976 B (identical)** |
| zImage SHA-256 | `9f8d12cb…c9387` | `e3e751e0…de5c` (**differs**) |
| Banner | `Linux version 6.6.0 (leander@testbench) (clang 23.1.7, LLD 23.1.7) #2 SMP Mon Dec 28 16:43:20 CET 2026` | `#1 SMP Mon Dec 28 17:34:46 CET 2026` |

## Root cause of the hash difference (measured, not guessed)

Byte-level comparison of the two `vmlinux` files (and the uncompressed
`Image`) shows **exactly 41 differing bytes in 6 clusters**, all
build-time-derived — no config, source, or compiler difference exists:

| # | Bytes | Location (symbol / section) | Cause |
| --- | --- | --- | --- |
| 1 | ~20 | `linux_banner` (`.rodata`) and `init_uts_ns` (`.data`) | `UTS_VERSION` string: build timestamp (`Mon Dec 28 16:43:20` vs `17:34:46 CET 2026`) **and build number** (`#2` vs `#1`, from the per-`O=` `.version` file) via `include/generated/utsversion.h` |
| 2 | 20 | `_note_41` (`.notes`) | GNU build-id note — a content hash that changes because cause 1 changed |
| 3 | 3×3 | `__irf_start` (`.init.data`, embedded initramfs cpio) | cpio `newc` **mtime fields** of entries `dev`, `dev/console`, `root`: `gen_initramfs.sh` embeds the build time unless `-d` is passed (`usr/Makefile` passes `-d "$(KBUILD_BUILD_TIMESTAMP)"` only when that variable is set) |

`compile.h` (host/user/compiler) is identical. Compression amplifies
those 41 plaintext bytes into 9.8% differing bytes in the compressed
zImage (measured: 1,198,095 of 12,222,976 bytes).

Fix path (proposal, not applied): exporting `KBUILD_BUILD_TIMESTAMP`
covers causes 1 and 3 (`init/Makefile` uses it for the banner timestamp;
`usr/Makefile` forwards it to `gen_initramfs.sh -d`); a fresh `O=`
directory or `KBUILD_BUILD_VERSION` removes the build-number difference.
Whether the result is then bit-identical is **unverified** — no further
build was run for this document.

## Classification

- **Reproducible configuration: YES** — identical `.config` hash,
  identical size, identical symbols.
- **Successful repeated clean build: YES** — exit 0 from a fresh output
  directory via the committed script (first full run in permanent layout).
- **Bit-for-bit reproducible output: NO** — solely due to embedded
  build timestamp/build-number, GNU build-id, and initramfs cpio
  mtimes (three causes above). Achievable in principle with a fixed
  `KBUILD_BUILD_TIMESTAMP`/version policy; **not applied here** (no
  forcing changes to chase a hash, and bit-identity remains unproven).
  Recorded as a proposal for the packaging milestone.

Disk note: clean build used a separate output dir; the archived
Phase-1/2 build in `builds/bueller/` was not touched.
