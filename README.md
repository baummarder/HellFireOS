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
  component inventory (248 components, licences unknown-treated) ·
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

External findings are attributed and labelled by evidence level throughout (**Verified** =
published specification/documentation; **Reported** = findings reported by the community,
not independently verified project results; **Experimental** = observed but not yet
reproduced; **Hypothesis** = untested explanation; **Unknown** = not yet established;
**Planned** = future work). Unknowns are marked rather than guessed.

## Known source conflicts

Some sources disagree. HellFireOS documents the disagreement instead of picking a side:

- **Bluetooth version:** 4.0 (current German Wikipedia, MGWiki mirror) vs. 3.0 (TechInfoDepot,
  model CL1130). Unresolved; Amazon's own 2014 specification was not found.
- **Wi-Fi standard:** 802.11ac is listed in one Wikipedia reading and missing from a mirror.
  Not re-confirmed.
- **Latest system version:** Fire OS 5.2.7.4 (German Wikipedia, toolkit README) vs. 5.2.7.2
  (a Wikipedia mirror's older table). The 5.2.7.4 entry is the more recent one.
- **Two 51.1.4.0 builds:** `514006420` and `514005520` differ in build string; the eFuse rule's
  exact scope is not settled.
- **Downgrade barrier (eFuse):** documented only in 2014–2015 community reports. No Amazon or
  primary hardware source was found.
- **postmarketOS status:** the device category page lists `amazon-bueller` with the "Booting"
  column set to "No". This is the authoritative reading of that column.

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
