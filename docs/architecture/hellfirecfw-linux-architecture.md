# HellFireCFW Architecture — Linux Userspace for `bueller`

Design study (2026-12-28), off-device. HellFireCFW is a conventional
**Linux** firmware (Arch Linux ARM preferred, Debian ARMHF alternative,
minimal custom rootfs as fallback) — *not* Android. Gates G1–G3 NOT
PASSED ([../research/BOOT_SAFETY_GATES.md](../research/BOOT_SAFETY_GATES.md));
no rootfs exists yet. Hardware facts: [shared foundation](shared-hardware-foundation.md).

```mermaid
flowchart TD
    SVC["Services<br/>sshd · networking · logging · watchdog"]
    INIT["init system<br/>systemd (distro) or OpenRC/busybox flavor"]
    USER["Userspace<br/>coreutils · package mgmt · CA certs"]
    KERN["Bueller kernel profile<br/>mainline + ath6kl/atl1c/DRM_MSM"]
    FW["Firmware files<br/>ath6k fw · softmac · (GPU a300)"]
    HW["APQ8064 hardware"]
    SVC --> INIT
    INIT --> USER
    USER --> KERN
    KERN --> HW
    FW --> KERN
```

## Candidate comparison (support verified 2026-12-28, not assumed)

| Aspect | Arch Linux ARM (ALARM) | Debian armhf | Minimal custom rootfs |
| --- | --- | --- | --- |
| ARMv7 status | Generic `armv7` platform + `ArchLinuxARM-armv7-latest.tar.gz` rootfs listed on official downloads page; platform list is old boards, site ©2026 (*Verified presence; package freshness not inspected*) | Official **armhf** port: requires ARMv7 + Thumb-2 + VFPv3-D16 (Krait 300 exceeds this); trixie release tree has an `armhf/` path HTTP 200 (*Verified*) | N/A — own choice (Buildroot/BusyBox-era tooling) |
| Init | systemd (ALARM default) | systemd (official default; alternatives possible) | OpenRC/BusyBox init (own choice) |
| Packages | Rolling `armv7h` repos; volunteer-maintained project — **maintenance cadence is the risk** ([U] freshness per-package unverified) | Stable/testing suites, signed repos, LTS-aware lifecycle — strongest maintainability story | Only what we build; full maintenance burden on project |
| Fit for a fixed-function TV box | Rolling updates are a poor fit for an appliance that must not break unattended | **Best fit:** pinned release + security backports, headless-friendly | Best control, worst upkeep |
| Kernel integration | Bring own kernel package (mainline profile) | Bring own kernel package; may conflict with Debian kernel-version expectations (old hardware, in-house kernel anyway) | Own kernel by construction |

**Reading:** Debian armhf is the lowest-risk *distribution* base on paper
(official release architecture, systemd, stable updates). ALARM's generic
armv7 rootfs exists today, but rolling-release + volunteer maintenance on
a 2014 32-bit target is a sustainability question to re-verify before
committing. A **minimal custom rootfs** (small static init + selected
packages, e.g. BusyBox/OpenRC + dropbear + wpa_supplicant) is the most
realistic *first* milestone — it de-risks boot-to-shell before any distro
packaging debate — then re-base onto Debian armhf once hardware works.

## Proposed filesystem structure (either distro base)

```
/               read-only base (ro squashfs/erofs-style, A/B-capable later)
/data           persistent state (users, SSH keys, NetworkManager/DHCP state)
/var/log        volatile or capped logs (eMMC wear + tiny storage!)
/lib/modules    bueller kernel modules (if modular profile chosen)
/lib/firmware   ath6k (hw3.0 fw.ram.bin/bdata.bin_usb; softmac from persist) + provisioning
/boot           kernel + DTB (layout gated by G1; nothing written pre-gate)
```
Storage reality: 8 GB eMMC (~4.5 GB user-visible on stock), aged NAND —
prefer read-only root, minimal logging to flash, no swap file by default.

## Service plan (first usable system)

- **init:** systemd (distro) — units: `sshd` (recovery/admin lifeline),
  networking (NetworkManager or systemd-networkd; Ethernet atl1c primary,
  Wi-Fi ath6kl_usb secondary), `systemd-journald` capped/volatile,
  watchdog, thermal (tsens) monitoring.
- **Input/display:** DRM/KMS console first (msm HDMI), then a minimal
  compositor/TV shell only after input exists; BT remote needs the
  shared AR3002 transport solution — **no input, no usable CFW** (CEC is
  a bonus path blocked by missing MSM CEC too).
- **Audio:** blocked today (no APQ8064 ALSA machine) — CFW v1 is
  video+network+SSH only; HDMI audio included in that blocker.
- **Updates:** A/B or image-based with rollback to a known-good slot;
  never in-place rolling updates on the only bootable partition (G3).
- **Offline operation:** fully functional without network after install
  (SSH + local shell); updates optional, never forced.

## Known blockers (shared, from hardware matrix)

Boot acceptance G1 → board wiring G2 (supplies/pins) → AR3002 BT
transport → audio machine → CEC. Ethernet/Wi-Fi/eMMC/display drivers
compile today; *function* on bueller hardware is unproven for all of them.

## Development roadmap (CFW)

1. Minimal rootfs skeleton on host (initramfs-style, serial/network
   console assumptions documented) — compiles, doesn't boot (G1).
2. Debian armhf debootstrap evaluation on host (size/package census on
   2 GB RAM / 8 GB eMMC budget) — paper/host phase.
3. Kernel profile finalisation with shared foundation (see
   [kernel-interface-strategy.md](kernel-interface-strategy.md)).
4. Gated hardware steps only via [BOOT_SAFETY_GATES.md](../research/BOOT_SAFETY_GATES.md).

## Sources

| Source | Publisher | Accessed | Tier |
| --- | --- | --- | --- |
| Arch Linux ARM platforms/download pages https://archlinuxarm.org/platforms/armv7, https://archlinuxarm.org/about/downloads (`ArchLinuxARM-armv7-latest.tar.gz`) | Arch Linux ARM | 2026-12-28 | Primary (project) |
| Debian armhf port page + ports index (ARMv7/Thumb-2/VFPv3-D16 requirement) https://www.debian.org/ports/armhf/ | Debian Project | 2026-12-28 (curl; webfetch blocked) | Primary (project) |
| Debian trixie `armhf/` release tree exists (HTTP 200) https://www.debian.org/releases/trixie/armhf/ | Debian Project | 2026-12-28 | Primary (project) |
| postmarketOS/Nura APQ8064 kernel-removal blog (mainline shift precedent) | postmarketOS/Nura | 2026-12-28 | Secondary |
| This repo: [hardware support](../research/bueller-hardware-support.md), [firmware inventory](../research/firmware-5.2.7.4-inventory.md) | Project | 2026-12-28 | Primary (analysis) |
