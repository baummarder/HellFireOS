# HellFireOS Roadmap

Realistic stages from research to a usable system. Statuses are honest: **nothing on this
roadmap is completed** beyond the documentation created alongside it. A stage moves only
when its exit questions are answered from verifiable sources.

| Stage | Status | Exit criteria / open questions |
| --- | --- | --- |
| 1. Device research & documentation | In progress | Device profile with sourced specs; remaining unknowns tracked (revisions, partition layout) |
| 2. Boot process & firmware analysis | Not started | Partition layout, signing/acceptance path, rollback/fuse state answered from primary sources — see [boot process research](docs/research/boot-process.md) |
| 3. Development environment | Planned | Reproducible host setup for whatever codebase stage 2/4 selects |
| 4. Kernel & driver research | In progress (GPU/SoC survey started) | APQ8064/Adreno 320 support surveyed in upstream/community trees (GPU: partly done, see [hardware notes](docs/research/hardware.md)); input/HDMI paths identified |
| 5. Initial boot experiments | Planned | Blocked by stages 2–4; any experiment documented with recovery path first |
| 6. Hardware support | Planned | Display, remote/input, networking, audio working under the chosen approach |
| 7. First usable system | Planned | Daily-usable basics (boot, input, display, apps) on a sacrificial test unit |
| 8. Long-term development | Planned | Updates, documentation, and community maintenance processes |

## Principles

- **No stage skipping.** Flashing/boot experiments before stage 2 answers would risk
  permanently bricking fused devices.
- **Evidence before claims.** Each stage's findings enter `docs/` with sources and
  evidence labels, following the levels used across this repository.
- **Original firmware first.** Recovery options are preserved before experiments; see the
  [stock Fire OS guide](docs/guides/stock-fire-os.md) for today's surrounding research.
