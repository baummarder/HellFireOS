# HellFireOS Roadmap

Realistic stages from research to a usable system. Statuses are honest: **nothing on this
roadmap is completed** beyond the documentation created alongside it. A stage moves only
when its exit questions are answered from verifiable sources.

| Stage | Status | Exit criteria / open questions |
| --- | --- | --- |
| 1. Device research & documentation | In progress | Device profile with sourced specs; remaining unknowns tracked (revisions, partition layout) |
| 2. Boot process & firmware analysis | In progress (exit criteria unmet) | Partition layout (2014 single-unit table Reported; 5.2.7.4/revision layout open), signing/acceptance path, rollback/fuse state answered from primary sources — see [boot process research](docs/research/boot-process.md), [development status](docs/research/DEVELOPMENT_STATUS.md), and [boot safety gates](docs/research/BOOT_SAFETY_GATES.md) (G1 NOT PASSED) |
| 3. Development environment | In progress (host kernel build reproduced) | Reproducible host setup: `scripts/build-kernel.sh` builds generic + Bueller-targeted v6.6 kernels/DTBs with clang (see [kernel bring-up](docs/research/bueller-kernel-bringup.md)); clean-environment rerun still to document |
| 4. Kernel & driver research | In progress (Phase 1: Bueller config + DTS skeleton compile) | APQ8064/Adreno 320 support surveyed; Bueller config fragment (ath6kl_usb/atl1c/pcie-qcom delta) and DTS skeleton compile (see [kernel bring-up](docs/research/bueller-kernel-bringup.md) hardware matrix); input/HDMI board wiring, BT transport, audio machine still open |
| 5. Initial boot experiments | Planned | Blocked by stages 2–4 and gates G1 (boot acceptance), G2 (board description), G3 (recovery guarantee) — see [next steps](docs/research/NEXT_STEPS.md); any experiment documented with recovery path first |
| 6. Hardware support | Planned | Display, remote/input, networking, audio working under the chosen approach — per-project designs in [system overview](docs/architecture/system-overview.md) (HellFireOS/Android and HellFireCFW/Linux remain separate) |
| 7. First usable system | Planned | Daily-usable basics (boot, input, display, apps) on a sacrificial test unit |
| 8. Long-term development | Planned | Updates, documentation, and community maintenance processes |

## Principles

- **No stage skipping.** Flashing/boot experiments before stage 2 answers would risk
  permanently bricking fused devices.
- **Evidence before claims.** Each stage's findings enter `docs/` with sources and
  evidence labels, following the levels used across this repository.
- **Original firmware first.** Recovery options are preserved before experiments; see the
  [stock Fire OS guide](docs/guides/stock-fire-os.md) for today's surrounding research.
