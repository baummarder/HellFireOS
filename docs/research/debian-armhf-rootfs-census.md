# Debian ARMHF Rootfs Census — Bueller Storage Feasibility

Metadata-based estimate (2026-12-28), host-only. No rootfs was built or
downloaded; numbers are **package-index estimates, not installed-system
measurements**.

## Method & provenance

- Index: `https://deb.debian.org/debian/dists/trixie/main/binary-armhf/Packages.gz`
  (12,731,975 B, SHA-256 `36854727…0bec34`, saved to
  `~/Development/HellFire/downloads/debian-trixie-armhf-Packages.gz`;
  Last-Modified 2026-11-21). Debian armhf requires ARMv7 + Thumb-2 +
  VFPv3-D16 (official port page) — Krait 300 qualifies.
- Resolver: `scripts/census-debian-armhf.py` — first-alternative
  dependency closure over the index (Provides-aware). Full package
  lists/sizes: `~/Development/HellFire/rootfs/debian-armhf-census.txt`.

## Results (index estimates)

| Profile | Packages | Download (.deb sum) | Installed (`Installed-Size` sum) |
| --- | --- | --- | --- |
| Essential only (reference) | 63 | 24.4 MB | 103.0 MiB |
| **A — Minimal base** (systemd-sysv, apt, e2fsprogs, kmod, udev, login/passwd, procps, dash, util-linux, perl-base, debianutils, libc…) | 81 | 29.8 MB | **111.8 MiB** |
| **B — Basic appliance** (A + openssh-server, wpasupplicant, iw, ca-certificates, curl, ethtool, usbutils, bash, sudo) | 134 | 43.5 MB | **152.5 MiB** |

Profile B caveat: `firmware-atheros` is **absent from the main index**
(it lives in Debian's non-free-firmware component, not fetched here) —
ath6kl firmware must come from there or from linux-firmware files
directly (naming hw1.2/hw1.3 `fw-2/fw-3.bin` vs driver `fw.ram.bin`
expectations noted in hardware docs). Everything else resolved with
zero missing dependencies.

## Storage feasibility (assumptions stated)

Assumptions (not measurements): ext4 overhead +7%; kernel+zImage+
modules allowance 20 MiB; logs volatile or capped at 200 MiB; apt cache
purged after install (0 steady-state); update headroom = one extra
rootfs copy (A/B ambition).

| Scenario | Approx. footprint | vs reported userdata (~5.7 GiB, 2014 GPT table) | vs stock `system` partition (768 MiB, 2014 table) |
| --- | --- | --- | --- |
| Profile A ×2 slots + kernel + logs | ~450 MiB | fits easily (~8%) | fits, tight-ish |
| Profile B ×2 slots + kernel + logs | ~530 MiB | fits easily (~9%) | fits, no slack for growth |

**Conclusion:** storage is *not* a blocker for either profile **if** a
userdata-sized partition can host the rootfs. Whether the boot layout
permits that (partition changes are G1/G3-gated production decisions,
and current-build partition sizes are still *Unknown*) is the open
question — no partition plan is assumed or invented here. The nominal
8 GiB eMMC must not be treated as rootfs space: stock boot partitions
occupy the first ~1.6 GiB by the 2014 table.

## Comparison

- **Debian armhf:** official release architecture, systemd, signed
  stable repos, apt — most maintainable distribution option; census
  above quantifies it (~112–153 MiB installed).
- **Arch Linux ARM armv7:** generic rootfs tarball exists upstream
  (Phase-4 verified); rolling model + volunteer cadence fit a fixed
  appliance poorly; no size census performed (indices not fetched).
- **Minimal custom rootfs:** smallest and most controlled, but every
  package/security update becomes project work. Realistic *first*
  milestone (kernel + initramfs-scale userspace), then re-base onto
  Debian armhf once hardware works.

## Unknowns

Installed-size ≠ on-disk usage (initramfs, dpkg alternatives, locales
stripping); non-free-firmware ath6k contents/naming; systemd minimum
kernel options on APQ8064 (expected met by multi_v7 — verify at build
time, see kernel-interface proposals); partition layout decision (gated).

Sources: Debian armhf port page + trixie index (primary, URLs/hashes
above); this repo's [hardware support](bueller-hardware-support.md) and
[firmware inventory](firmware-5.2.7.4-inventory.md) for storage facts.
