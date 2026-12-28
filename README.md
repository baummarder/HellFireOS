# HellFireOS

> You own the right.

## What is this project?

HellFireOS is an open-source project to create a custom operating system for the
first-generation Amazon Fire TV Box, also known by its codename **bueller**.

The goal is to provide device owners with a complete alternative to the
stock software—one that gives them more control over their hardware and the
software running on it.

## Project status

HellFireOS is an early-stage research project and is **In Development**. **No working custom OS, firmware
image, or installable system exists yet.** Current work is device research, firmware analysis,
and kernel bring-up: what the hardware is, how the stock Fire OS system behaves, and
what stands between this device and an alternative operating system. See the
[roadmap](ROADMAP.md) for stages and honest statuses.


## Community and contributions

- [Code of Conduct](CODE_OF_CONDUCT.md)
- [Accessibility statement](ACCESSIBILITY.md) — current scope, limitations, and how to report barriers
- [Contributing guide](CONTRIBUTING.md) — documentation, research, tests, and safety boundaries
- [Security policy](SECURITY.md) — private vulnerability reporting
- [Issue templates](.github/ISSUE_TEMPLATE/) and [pull request template](.github/PULL_REQUEST_TEMPLATE.md)

## Documentation

Technical documentation lives in [`docs/`](docs/):

- [Device profile — `bueller`](docs/device/bueller.md) — sourced hardware specifications
- [Stock Fire OS guide](docs/guides/stock-fire-os.md) — temporary root, debloating, and
  launcher research on the original Amazon system (separate from HellFireOS itself)
- Research notes: [hardware](docs/research/hardware.md) ·
  [firmware](docs/research/firmware.md) · [boot process](docs/research/boot-process.md) ·
  [firmware 5.2.7.4 inventory](docs/research/firmware-5.2.7.4-inventory.md) ·
  [mainline APQ8064 audit](docs/research/apq8064-mainline-audit.md)
- [Development status](docs/research/DEVELOPMENT_STATUS.md) — 2026-12-28 technical
  audit synthesis (verified vs. reported vs. unknown) ·
  [Next steps](docs/research/NEXT_STEPS.md) — prioritised, gated development plan
- [Vendor blob manifest](docs/research/vendor-blob-manifest.md) — stock proprietary
  component inventory (248 components; upstream redistribution exceptions documented) ·
  [Kernel reproducibility](docs/research/kernel-reproducibility.md) ·
  [Debian armhf census](docs/research/debian-armhf-rootfs-census.md)
- [Boot safety gates](docs/research/BOOT_SAFETY_GATES.md) — G1/G2/G3 all **NOT PASSED** ·
  [Boot chain & acceptance](docs/research/boot-chain-acceptance.md) ·
  [Signing safety case](docs/research/signing-safety-case.md) ·
  [Fuse-readability study](docs/research/fuse-readability-study.md) ·
  [Board wiring evidence](docs/research/board-wiring-evidence.md) — Phase-3 paper studies
- [OS paths](docs/architecture/os-paths.md) — Android-based, mainline-Linux, and stock-based options compared
- [System overview](docs/architecture/system-overview.md) — HellFireOS (Android) +
  HellFireCFW (Linux) as separate projects on a shared hardware foundation ·
  [Android](docs/architecture/hellfireos-android-architecture.md) ·
  [Linux/CFW](docs/architecture/hellfirecfw-linux-architecture.md) ·
  [Shared hardware](docs/architecture/shared-hardware-foundation.md) ·
  [Kernel strategy](docs/architecture/kernel-interface-strategy.md) ·
  [Build infrastructure](docs/architecture/build-infrastructure.md)
- [Architecture](docs/architecture/hellfireos-architecture.md) — constraints and open questions
- [Third-party tools](docs/tools/third-party-tools.md) — external projects, licenses, and status

Host-side kernel build scripts, firmware-analysis tooling, and automated repository checks are now present; this does not mean a complete OS or installable image exists. External findings are attributed and labelled by evidence level throughout (**Verified** =
published specification/documentation; **Reported** = findings reported by the community,
not independently verified project results; **Experimental** = observed but not yet
reproduced; **Hypothesis** = untested explanation; **Unknown** = not yet established;
**Planned** = future work). Unknowns are marked rather than guessed.

## Known source conflicts

Resolved and remaining source conflicts are tracked in
[Development status](docs/research/DEVELOPMENT_STATUS.md). Current conclusions
include Bluetooth 4.0 and Wi-Fi 802.11a/b/g/n (both Reported-convergent), while
the exact scope of the historical 51.1.4.0 rollback/eFuse reports and the
current boot-acceptance state remain unresolved. The 5.2.7.4 package used for
static analysis is build 656639420; it must not be conflated with other builds.
The project keeps community reports distinct from primary-source verification.

## Contributing

Issues and pull requests are welcome. Please read the documentation above first, keep
claims sourced, and open an issue before large changes. Research involving security
findings should follow the boundaries in the stock Fire OS guide and be reported
responsibly.

For an overview of external projects researched for HellFireOS, see
[Used Projects](USED_PROJECTS.md).

## License

HellFireOS is licensed under the **Apache License 2.0** — see [LICENSE](LICENSE).
Third-party components keep their own licenses; see
[Third-party tools](docs/tools/third-party-tools.md).
