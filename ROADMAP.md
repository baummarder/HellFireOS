# HellFireOS Roadmap

Realistic stages from research to a usable system. Host-side tooling and kernel
compilation are real milestones, but **no custom OS has booted on `bueller`** and
no installable system exists. A stage advances only when its exit questions are
answered with reproducible evidence.

| Stage | Status | Exit criteria / open questions |
| --- | --- | --- |
| 1. Device research & documentation | In progress | Device profile and component inventory documented; board revisions and current partition layout remain unknown. |
| 2. Boot process & firmware analysis | In progress (exit criteria unmet) | Boot acceptance, signing path, rollback/fuse state, and current partition layout need primary-source evidence. G1 remains NOT PASSED; see [boot safety gates](docs/research/BOOT_SAFETY_GATES.md). |
| 3. Development environment | Host build tooling implemented; clean-environment reproducibility open | `scripts/build-kernel.sh` builds generic and Bueller-targeted v6.6 kernel/DTB outputs on the host. A clean-environment rerun remains outstanding; zImage bit-for-bit reproducibility is not yet proven. |
| 4. Kernel & driver research | Host-side kernel bring-up and Phase-5 feasibility research completed | Bueller config fragment and DTS skeleton compile on host. Vendor blob inventory, Debian armhf census tooling, and kernel reproducibility analysis exist. Board wiring, BT transport, audio machine, and real hardware support remain open. |
| 5. Initial boot experiments | Planned — strictly gated | No device experiment until G1 (boot acceptance), G2 (board description), and G3 (recovery guarantee) are all passed and reviewed. |
| 6. Hardware support | Planned | Display, remote/input, networking, and audio working under the eventual chosen approach. HellFireOS/Android and HellFireCFW/Linux remain separate projects on shared hardware research. |
| 7. First usable system | Planned | Daily-usable basics (boot, input, display, apps/media) on a sacrificial test unit, with a reproducible build and recovery plan. |
| 8. Long-term development | Planned | Updates, security maintenance, documentation, and community processes. |

## Phase terminology

“Phase 5 host feasibility” in the research reports is an internal research
milestone (vendor-blob inventory, kernel reproducibility, and Debian package
census). It is **not** Roadmap Stage 5, which means initial device boot
experiments and remains blocked by G1/G2/G3.

## Principles

- **No stage skipping.** No flashing, boot, downgrade, unlock, eFuse, fastboot/EDL,
  or repartitioning experiments while the safety gates remain unmet.
- **Evidence before claims.** Host compilation proves that an artifact builds,
  not that it works on the target board.
- **Original firmware stays private.** Publish hashes, inventories, and analysis;
  never commit or distribute proprietary firmware, blobs, or APKs.
- **Separate projects stay separate.** HellFireOS targets Android; HellFireCFW
  targets Linux. Shared hardware work does not merge their userspaces.
