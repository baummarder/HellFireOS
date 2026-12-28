# Firmware Inventory — Fire OS 5.2.7.4 Official Update Package

Static, off-device analysis of the official `bueller` update package,
performed 2026-12-28 with the scripts in [`scripts/`](../../scripts/).
No device was used, nothing was installed or flashed, and **the firmware
itself is not in this repository** (Amazon firmware is proprietary; only
hashes, sizes, and factual metadata are recorded here). Partition-write
behaviour of the package is summarised as an inventory fact; no flashing
steps are reproduced, per the repository safety rule in
[boot-process.md](boot-process.md).

## Package identification

| Property | Value |
| --- | --- |
| File name | `update-kindle-bueller-51.6.5.6_user_656639420.bin` |
| Producer version string | Fire OS 5.2.7.4 (656639420), build `51.6.5.6_user_656639420`, Android 5.1.1 / `LVY48F`, `release-keys` |
| Package type | Full package (`binary_type=full`, `sign_type=release` in `ota.prop`) |
| Size | 457,220,693 bytes |
| MD5 | `9d6381af3959c53032be5ebf5be4b862` — matches the FTVDB metadata record for build 656639420 |
| SHA-256 | `852c89565ecde8307dfe8fca54b199b915e525092accb642061caa6049254442` |
| HTTP Last-Modified (origin) | 2021-08-10 (matches `ro.build.date`) |
| Source record | FTVDB build page for 656639420 (metadata only; file served from Amazon CloudFront/S3) |
| Signing certificate | Self-signed `CN=lab126, OU=Lab126, O=Android, C=US`, valid 2011-09-07 to 2039-01-23 (`META-INF/CERT.RSA`, SignApk) |
| Entry count | 29 files, 763,637,820 bytes uncompressed |

Tooling used: [`inventory_update.py`](../../scripts/inventory_update.py)
(zip inventory, per-file SHA-256, metadata extraction, certificate
summary), [`analyze_bootimg.py`](../../scripts/analyze_bootimg.py),
[`apply_transfer.py`](../../scripts/apply_transfer.py). Re-running them on
a locally downloaded copy reproduces every number below.

## Package contents (inventory facts)

Partition images and their SHA-256 (sizes in bytes):

| Entry | Size | SHA-256 |
| --- | --- | --- |
| `boot.img` | 6,623,232 | `660d29742f562bc22c3abf3cbf0f19d1b43e7a04f85fda69a89113d37ee4cf00` |
| `images/emmc_appsboot.mbn` (`aboot`) | 604,692 | `015c13d3b1d3236e564f91eb92ecd9a4d637b6ac93a2cf37cad83351f49ffe14` |
| `images/sbl1.mbn` | 79,888 | `43816bf41e0b87b448c4038eac713a3c98c8c57e34cef34dbf91b7bd05681476` |
| `images/sbl2.mbn` | 137,320 | `2991fc42988b8c83e3ecb3254278edaeb2191ab0906287fda71c12335f1360b0` |
| `images/sbl3.mbn` | 309,728 | `0043659438c8a27e0195eb644ace50ee0a0f07b8ccbefb41bee4b8cc27dbba97` |
| `images/tz.mbn` | 215,728 | `682a7160ed7bee5e9f5a3f7833eee0a287d279f54886c8dd99cc4d8cd143c01c` |
| `images/rpm.mbn` | 144,748 | `1a60547219e55bea1517122601ad12a1b2b75ea43de0464e58ab64c0b109b6a7` |
| `images/NON-HLOS.bin` (`modem`) | 8,357,376 | `b506de25b5451dc7ec0da8fd2d7286fb655da01137f5bcd40058adc31a923836` |
| `images/splash480p.img` | 26,532 | `0ffc2388a5ac1d8ab64bb5da7dfc9d77d9092f62837a17c3404d20655c0b8649` |
| `images/splash720p.img` | 47,748 | `fe8cdfa48cd615579da24f60e17f0b0765167583b076c2998f52b9feaf62a18f` |
| `images/splash1080p.img` | 79,623 | `f0ebcaafcdda35f8077c4b63f57136b00fec567b71faafc4e997cc907bf45a9c` |
| `system.new.dat` + `system.transfer.list` | 746,434,560 | block-image OTA payload (below) |
| `META-INF/com/android/otacert` | 1,643 | recovery OTA certificate |
| `META-INF/com/amazon/android/target.blocklist` | 3,160 | block ranges written to `/cache/recovery/` by the updater |

The updater script (summarised, not reproduced) asserts
`ro.product.device == "bueller"`, then updates the `system` partition via
the block-image path and writes these images to their same-named GPT
partitions under `/dev/block/platform/msm_sdcc.1/by-name/`: `boot`,
`aboot`, `sbl1`, `sbl2`, `sbl3`, `tz`, `rpm`, `modem`, `splash480p`,
`splash720p`, `splash1080p`. No `recovery`, `persist`, `cache`, or
`userdata` image is in this package. One conditional deserves note as a
fact of the package: if the running build's fingerprint contains
`51.1.`, the updater creates a `last_force_verify` cookie in the cache
partition's recovery directory. The cookie's effect on recovery
verification is *Unknown*; it is a concrete lead for the signing research
in [NEXT_STEPS.md](NEXT_STEPS.md) S-2.

Partition names in this final stock package match the 2014 single-unit
GPT table recorded in [boot-process.md](boot-process.md) for every shared
name, and the stock ramdisk mounts `system`, `cache`, `userdata`,
`misc`, and `modem` (vfat, at `/firmware`) by the same by-name paths.
That corroborates the *names*; per-partition sizes on 5.2.7.4 units remain
*Unknown* (sizes are not in this package).

## System image reconstruction

`system.transfer.list` is transfer-list **version 3** with only `erase`
and `new` commands: `new` covers 182,235 blocks of 4 KiB in 14 ranges
(exclusive-end semantics — the range lengths sum exactly to the header
total and to `system.new.dat`'s byte size, which is a raw block stream,
not a sparse container). Reconstruction with
[`apply_transfer.py`](../../scripts/apply_transfer.py) yields a valid
805,306,368-byte (768 MiB) ext4 image, 196,608 blocks — the `system`
partition size from the 2014 table, now corroborated for this build.
Stock properties of note: `ro.product.board=MSM8960`,
`ro.board.platform=msm8960`, `ro.hardware.audio.primary=mpq8064`,
`ro.sf.lcd_density=320`, `ro.hdmi.enable=true`,
`ro.bluetooth.remote.autoconnect=true`, security patch level 2019-07-01,
build project `bueller_ship_5274`.

## Stock kernel (from `boot.img`, IKCONFIG extraction)

| Property | Measured value |
| --- | --- |
| Boot image header | v0, page size 2048, `os_version` field 0 |
| Kernel image | 6,009,568 bytes at `0x80208000`, gzip-compressed zImage |
| Ramdisk | 606,584 bytes at `0x82200000`, gzip cpio, 43 entries |
| Tags address | `0x80200100` (ATAG-based parameter passing) |
| Kernel command line | `androidboot.hardware=qcom user_debug=22 msm_rtb.filter=0x3F ehci-hcd.park=3 maxcpus=2 androidboot.selinux=enforcing` |
| Appended DTB | **None** — no FDT magic anywhere in `boot.img` or the decompressed kernel; `# CONFIG_USE_OF is not set` |
| Kernel banner | `Linux version 3.4.0-perf-g1ecf77d573f (build@i3-ri-14-use1a-b-15) (gcc version 4.8 (GCC) ) #1 SMP PREEMPT Tue Aug 10 21:10:45 UTC 2021` |
| IKCONFIG | Present, 4,038 lines |

This resolves the audit's previously *Unknown* stock kernel identity:
**Linux 3.4.0-perf** (QUALCOMM MSM8960 downstream tree, gcc 4.8 — the same
2014-era compiler generation as other msm-3.4 Android kernels). The build
host and timestamp match `build.prop` exactly, cross-validating the
package's internal consistency.

Selected IKCONFIG facts (full config retained only locally with the image;
highlights published here):

- `CONFIG_MACH_APQ8064_BUELLER=y` — the stock kernel is compiled for a
  `bueller` *board file* with ATAGs, not device tree. There is therefore
  **no stock DTB to extract**; a future board description must be
  reconstructed from board-file-era sources, the config, and hardware
  identification (NEXT_STEPS S-4 revised accordingly).
- Graphics: `CONFIG_FB_MSM` with MDP40, HDMI/DTV incl.
  `CONFIG_FB_MSM_HDMI_MSM_PANEL_CEC_SUPPORT`, and `CONFIG_MSM_KGSL`
  (downstream fbdev + KGSL stack — not mainline DRM/MSM).
- Audio: `CONFIG_MSM_AUDIO_QDSP6`, `CONFIG_SND_SOC_MSM_QDSP6_HDMI_AUDIO`.
- Wireless: `CONFIG_WCNSS_CORE=y`, `CONFIG_BT_HCISMD=y`; conversely
  `CONFIG_PRIMA_WLAN`, `CONFIG_BCMDHD`, `CONFIG_BRCMFMAC` are all *not
  set* — the WLAN driver is not built-in (see modules).
- Storage/USB: `CONFIG_MMC_MSM` (SDC1), `CONFIG_USB_MSM_OTG`,
  `CONFIG_USB_EHCI_MSM`.

## Stock modules and HALs (from reconstructed system image)

Loadable modules shipped in `/lib/modules` include `ath6kl_usb.ko`
(5,764,936 bytes; `/lib/modules/wlan.ko` is a symlink to
`/system/lib/modules/ath6kl-3.5/ath6kl_usb.ko`), `alx.ko` (Qualcomm
Atheros ALX Ethernet; the ramdisk's `set_eth_mac.sh` loads it with MAC
address parameters — Ethernet is really provisioned this way),
`ozwpan.ko`, `radio-iris-transport.ko`, `adsprpc.ko`, and crypto modules
(`qce40`, `qcedev`, `qcrypto`). The ramdisk starts an `ath6kl-service`
and a `btremoted` service; its CEC daemon entry is commented out as "no
longer required for cec to function", consistent with CEC living in the
kernel HDMI panel driver above. HALs in `/lib/hw` include
`audio.primary.mpq8064.so`, `hdmi_cec.msm8960.so`,
`hwcomposer.msm8960.so`, `gralloc.msm8960.so`, `copybit.msm8960.so`, and
`bluetooth.default.so`; `/etc/DxHDCP.cfg` ships with the image.

Driver-family conclusions (*Verified on the stock image*): Wi-Fi =
ath6kl over USB; Ethernet = ALX; Bluetooth transport = WCNSS/SMD with a
dedicated remote daemon; display = FB_MSM/MDP40 + HDMI with kernel CEC;
audio = QDSP6/MPQ8064. Exact chip part numbers for Wi-Fi/BT/Ethernet
remain *Unknown* (NEXT_STEPS I-4) — module presence proves the driver
family, not the populated silicon, for parts that share drivers.

## Bootloader-stage strings (presence facts only)

String inventories of the shipped stage binaries (no behaviour claimed
beyond presence):

- `sbl1`/`sbl2`: paths under `secboot3/hw/msm8960/...` — the secure-boot
  v3 generation for MSM8960.
- `emmc_appsboot` (`aboot`/LK): banner `Lab126 Bootchain CA0`; contains
  `target/msm8960/atags.c` (ATAG handoff, matching the kernel side),
  GPT/MBR read paths, OpenSSL sources from Amazon's `sloane` bootloader
  tree, and the message `ERROR: Boot Invalid, RSA_KEY is NULL!` —
  presence of an RSA verification path in this build.
- `tz`: strings including `tzbsp_rollback_blow_tzapp_version`,
  `failsafe_image_max_version`, `image_version`.
- `sbl3`: `PlatformInfoVersionOverride`.

These establish that this build's chain *contains* signature
verification and trust-zone rollback-version machinery. Which images
each stage verifies, against which keys/fuses, and whether any acceptance
path for custom images exists remain *Unknown* (NEXT_STEPS S-2/S-3) —
strings are leads, not a boot diagram.

## Reproduction

```bash
python3 scripts/inventory_update.py <update.bin> --extract /tmp/extracted
python3 scripts/analyze_bootimg.py /tmp/extracted/boot.img --dump-config stock-config.txt
python3 scripts/apply_transfer.py /tmp/extracted/system.transfer.list \
    /tmp/system.new.dat /tmp/system.raw.img
debugfs -R 'ls -l /lib/modules' /tmp/system.raw.img
```

Companion documents: [development status](DEVELOPMENT_STATUS.md),
[boot process](boot-process.md), [next steps](NEXT_STEPS.md).
