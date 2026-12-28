# System Overview — HellFire Project (HellFireOS + HellFireCFW)

For a technically interested contributor who has not followed the research.
Status as of 2026-12-28. Companion details: [HellFireOS/Android](hellfireos-android-architecture.md),
[HellFireCFW/Linux](hellfirecfw-linux-architecture.md),
[shared hardware foundation](shared-hardware-foundation.md),
[kernel interface strategy](kernel-interface-strategy.md),
[build infrastructure](build-infrastructure.md),
[boot safety gates](../research/BOOT_SAFETY_GATES.md).

## What is being attempted

HellFire is an effort by device owners to run self-chosen operating
systems on the first-generation Amazon Fire TV box (`bueller`, Qualcomm
APQ8064, 2014). Two **separate** systems share one hardware/research base:

- **HellFireOS** — an Android-based operating system (Android framework,
  ART runtime, Bionic, Android services/HALs, APK compatibility).
- **HellFireCFW** — a Linux-based custom firmware (conventional Linux
  userspace: init system, package management, SSH/services), preferably
  Arch Linux ARM, alternatively Debian ARMHF (to be decided by evidence).

They are separate because an Android system and a Linux distribution are
different products: different kernels interfaces, userspace ABIs, update
models, and maintenance burdens. Pretending one image serves both would
serve neither.

```mermaid
flowchart TD
    HW["bueller hardware<br/>APQ8064 · Adreno 320 · QCA6234 · AR8152-B"]
    SH["Shared foundation<br/>hardware research · DTS · driver audit"]
    K1["HellFireOS kernel profile<br/>Android-oriented config"]
    K2["HellFireCFW kernel profile<br/>Linux-oriented config"]
    OS["HellFireOS (Android)<br/>framework · ART · HALs · APKs"]
    CFW["HellFireCFW (Linux)<br/>init · packages · services"]
    GATES["Gates G1 G2 G3<br/>all NOT PASSED"]
    HW --> SH
    SH --> K1
    SH --> K2
    K1 --> OS
    K2 --> CFW
    GATES -.->|"blocks all on-device work"| OS
    GATES -.->|"blocks all on-device work"| CFW
```

## What is shared, what is not

| Shared | Independent |
| --- | --- |
| Hardware identification and evidence (chips, buses, firmware files) | Userspace: Android framework vs Linux distribution |
| APQ8064 DTSI knowledge, driver availability audit | Kernel configuration profiles (see kernel-interface doc) |
| Build infrastructure patterns (workspace, pinning, logs) | Rootfs/image production and updates |
| Safety gates G1–G3 | Release cadence, app ecosystem, maintenance |

## How the kernel relates to both

One upstream kernel tree (pinned v6.6) is the research base. Each project
gets its own configuration profile over a shared baseline
(`multi_v7_defconfig` + `configs/bueller.config` today): HellFireOS will
need Android-specific options (binder, vendor graphics/audio paths);
HellFireCFW needs conventional Linux options (systemd/cgroups, modules,
firmware loading). Driver *knowledge* is shared; config *choices* diverge
where the userspaces demand it. Details: [kernel-interface-strategy.md](kernel-interface-strategy.md).

## Current technical status (honest summary)

- **Hardware:** identified (SoC/GPU/Wi-Fi/BT/Ethernet/audio chips,
  stock driver families) from teardown/FCC-derived sources + stock
  firmware analysis. Board wiring (voltages/pins) still Unknown.
- **Kernel:** compiles for both generic and Bueller-targeted configs
  (host-only, clang); DTS skeleton compiles. **No boot evidence exists.**
- **Boot:** locked chain; stock package inventoried; signing layers
  separated; fuse readability *not* established. Gates G1/G2/G3 all
  **NOT PASSED** — no on-device experiments are authorised.
- **Userspaces:** architecture designed on paper (this directory);
  no Android tree, no rootfs, no bootable image of either kind exists.

## Sources

Internal evidence base: [development status](../research/DEVELOPMENT_STATUS.md),
[firmware inventory](../research/firmware-5.2.7.4-inventory.md),
[mainline audit](../research/apq8064-mainline-audit.md),
[kernel bring-up](../research/bueller-kernel-bringup.md),
[hardware support](../research/bueller-hardware-support.md). External
sources are cited per-document with URLs/access dates.
