# HellFireOS

> You own the right.

## What is this project?

HellFireOS is an open-source project to create a custom operating system for the
first-generation Amazon Fire TV Box, also known by its codename **bueller**.

The goal is to provide device owners with a complete alternative to the
stock software—one that gives them more control over their hardware and the
software running on it.

## Project status

HellFireOS is an early-stage research project. **No working custom OS, firmware
image, or installable system exists yet.** Current work is device research and
documentation: what the hardware is, how the stock Fire OS system behaves, and
what stands between this device and an alternative operating system. See the
[roadmap](ROADMAP.md) for stages and honest statuses.

## Documentation

Technical documentation lives in [`docs/`](docs/):

- [Device profile — `bueller`](docs/device/bueller.md) — sourced hardware specifications
- [Stock Fire OS guide](docs/guides/stock-fire-os.md) — temporary root, debloating, and
  launcher research on the original Amazon system (separate from HellFireOS itself)
- Research notes: [hardware](docs/research/hardware.md) ·
  [firmware](docs/research/firmware.md) · [boot process](docs/research/boot-process.md)
- [Architecture](docs/architecture/hellfireos-architecture.md) — constraints and open questions
- [Third-party tools](docs/tools/third-party-tools.md) — external projects, licenses, and status

External findings are attributed and labelled by evidence level throughout (**Verified** =
published specification/documentation; **Community-reported** = findings reported by the
community, not independently verified project results; **Experimental** = observed but not
yet reproduced; **Hypothesis** = untested explanation; **Unknown** = not yet established;
**Planned** = future work); unknowns are marked rather than guessed.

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
