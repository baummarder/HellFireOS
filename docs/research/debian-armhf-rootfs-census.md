# Debian ARMHF Rootfs Census — Bueller Storage Feasibility

Host-only package metadata investigation (2026-12-28). No rootfs was built,
downloaded, installed, or measured. **The numerical package totals from the
first pass are withdrawn pending a corrected rerun.**

## Index provenance

- Debian trixie main armhf index:
  `https://deb.debian.org/debian/dists/trixie/main/binary-armhf/Packages.gz`
- Archived locally at
  `~/Development/HellFire/downloads/debian-trixie-armhf-Packages.gz`;
  reported size 12,731,975 bytes and SHA-256 prefix
  `36854727…0bec34` (full hash remains in the local workspace).
- Debian armhf targets ARMv7 + Thumb-2 + VFPv3-D16; Krait 300 meets that
  architecture baseline.

## Resolver implementation and limits

`scripts/census-debian-armhf.py` parses Debian control paragraphs, including
folded continuation lines. It filters records to `Architecture: armhf` or
`all`, follows `Pre-Depends` and `Depends`, respects parentheses when splitting
version expressions, chooses the first available alternative, and resolves
virtual package names through `Provides`.

This is a deliberately simplified estimator, **not an APT implementation**:

- version constraints are stripped, not evaluated against package versions;
- architecture restrictions and multiarch qualifier semantics are not fully
  modelled;
- the first available alternative/provider is selected, not APT's solver
  candidate policy;
- `Recommends`, `Suggests`, conflicts, breaks, replaces, and package
  installation ordering are not modelled;
- package `Installed-Size` sums are not actual filesystem measurements;
- the main index does not contain `non-free-firmware`, so firmware package
  coverage requires a separate index and must not be inferred from this run.

Unit tests cover folded fields, commas inside version expressions, architecture
filtering, and virtual providers. CI runs those tests and the repository
Markdown checker. These tests validate parser behaviour, not equivalence with
APT.

## Previous estimates — withdrawn

The initial script reported 63 / 81 / 134 packages and 103.0 / 111.8 / 152.5
MiB installed-size totals for Essential / Profile A / Profile B. That version
read only the first physical line of `Depends` and `Pre-Depends`, so it could
silently omit dependencies continued on subsequent lines. The resolver also
made simplified choices for alternatives and virtual packages. **Do not use
those package counts, totals, or derived 450–530 MiB storage projections for
design decisions.** They are retained here only as historical output, not as
validated estimates.

## Required validation before using any new totals

1. Run the corrected script against the exact archived `Packages.gz` index and
   preserve its full output and the index's full SHA-256 in the private workspace.
2. Compare package closure against `debootstrap` or `mmdebstrap` using matching
   trixie, armhf, component, and seed-package settings.
3. Include the `non-free-firmware` index only when evaluating firmware packages;
   record the selected repository components explicitly.
4. Measure an actual installed rootfs (including dpkg state, alternatives,
   generated files, locales, and filesystem overhead) before making storage
   claims.
5. Keep all partition-layout decisions gated by G1/G3; the historical 2014
   partition table is not proof of the layout on a current unit.

## Distribution comparison (qualitative only)

- **Debian armhf:** official architecture, stable repositories, systemd, and
  apt; likely the most maintainable appliance base, subject to current package
  availability and measured footprint.
- **Arch Linux ARM armv7:** a generic rootfs has been identified, but rolling
  release and 32-bit maintenance cadence are sustainability risks. No size
  comparison has been measured.
- **Minimal custom rootfs:** potentially smallest and most controlled, but
  security updates and package maintenance become project responsibilities.

No Linux distribution has been selected for HellFireCFW. The Android-based
HellFireOS and Linux-based HellFireCFW remain separate projects.

Sources: Debian armhf port documentation and the trixie package index above;
repository [hardware support](bueller-hardware-support.md) and
[firmware inventory](firmware-5.2.7.4-inventory.md).
