# Bueller Kernel Bring-up — Phase 1 (Host-Only)

Reproducible Bueller-targeted mainline kernel build configuration and DTS
skeleton, produced 2026-12-28. **Off-device only**: nothing was flashed,
no device was touched. A compiled kernel/DTB is *not* evidence of boot
compatibility — gates G1/G2/G3 from [NEXT_STEPS.md](NEXT_STEPS.md) remain
unmet. Predecessors: [mainline audit](apq8064-mainline-audit.md),
[firmware inventory](firmware-5.2.7.4-inventory.md),
[development status](DEVELOPMENT_STATUS.md).

## Kernel source and version

- Upstream Linux **v6.6** tarball from kernel.org
  (`https://cdn.kernel.org/pub/linux/kernel/v6.x/linux-6.6.tar.xz`),
  fetched and extracted by `scripts/build-kernel.sh`.
- Baseline configuration: `multi_v7_defconfig` (the config that already
  builds generic APQ8064 on this host). Bueller delta:
  [`configs/bueller.config`](../../configs/bueller.config).
- DTS skeleton: [`dts/qcom-apq8064-bueller.dts`](../../dts/qcom-apq8064-bueller.dts)
  (GPL-2.0, matching the upstream templates it derives from).

## Build environment

- Host: native x86_64 Linux; **no cross-gcc required** — builds use
  `ARCH=arm LLVM=1` with host clang 23.1.7 + LLD 23.1.7.
- Required host tools: `clang ld.lld flex bison bc curl tar xz pkg-config`
  (`bc` gates only zImage modes). `bc` was absent on the audit host (no
  sudo); GNU bc 1.07.1 built from source into a `/tmp` prefix was used.
- OpenSSL-4 hosts need the recorded workaround
  `HOSTLDLIBS_extract-cert=/usr/lib/libcrypto.so.3` (the script applies it
  automatically when applicable; see the audit doc). Out-of-tree builds
  (`O=`) under `<workdir>/build-<mode>/`; artifacts never enter the repo.
  Note: an in-tree-built source tree must be `mrproper`-clean first (the
  script fails loudly with instructions if not).
- **Permanent workspace (2026-12-28):** `~/Development/HellFire/` with
  `sources/linux-6.6/`, `builds/<mode>/`, `artifacts/{kernels,dtbs}/`,
  `firmware/{original,extracted,converted,analysis,metadata}/`,
  `downloads/`, `logs/`. The script auto-detects this layout vs the legacy
  `/tmp/opencode/hellfireos` layout (also `paths` mode to print resolution,
  and `$HELLFIRE_DEV_ROOT` override). Source tree and Bueller build were
  copied here after build 3 finished and hash-verified; the `/tmp`
  originals are retained until a later confirmed cleanup. Copied `O=`
  build directories are *archives* — for a fresh build, delete the copied
  `builds/<mode>` dir first (kbuild does not relocate `O=` dirs reliably).
  Firmware provenance: `~/Development/HellFire/firmware/README.md` +
  `firmware/metadata/*.json` (outside the repo on purpose: proprietary
  originals must never be committed).

## Configuration strategy

Baseline-first: start from the known-good `multi_v7_defconfig`, then apply
only evidence-justified deltas via the fragment (applied with
`scripts/config`, normalised with `olddefconfig`, then verified symbol by
symbol — the script aborts if a required symbol does not stick):

| Symbol | Baseline | Bueller | Why |
| --- | --- | --- | --- |
| `CONFIG_CFG80211` | `m` | `y` | dependency promotion for built-in ath6kl |
| `CONFIG_ATH6KL` | unset | `y` | AR6004 core (Kconfig: AR6003/AR6004 + CFG80211) |
| `CONFIG_ATH6KL_USB` | unset | `y` | AR6004 is USB-attached in QCA6234XH |
| `CONFIG_ATL1C` | unset | `y` | AR8152-B Ethernet (Kconfig: depends on PCI) |
| `CONFIG_PCIE_QCOM` | unset | `y` | PCIe host for the AR8152-B |
| `CONFIG_DRM_MSM` | `m` | `y` | Phase-2 promotion: `=m` silently excludes MSM/Adreno/HDMI objects from `zImage` builds (Phase-1 verified) |
| `CONFIG_QCOM_OCMEM`, `CONFIG_QCOM_COMMAND_DB` | `m` | **disabled** | their `|| =n` dep clauses cap `DRM_MSM` at `m`; neither feature exists on APQ8064 |

Kconfig-selected knock-ons (measured config diff): `CONFIG_CRC8=y`,
`CONFIG_CRYPTO_SHA256=y`. Everything else in the fragment restates baseline
`y` values for intent (`DRM_MSM_HDMI`, `SERIAL_MSM_CONSOLE`; `MMC_ARMMMCI`
is baseline `y`). Full measured diff vs fresh `multi_v7_defconfig`:
**+ATH6KL/ATH6KL_USB/ATL1C/PCIE_QCOM, promotions CFG80211+DRM_MSM `m→y`,
QCOM_OCMEM/QCOM_COMMAND_DB disabled, CRC8/CRYPTO_SHA256 selected** —
nothing else changes.

## Hardware support matrix

For each component: exists in v6.6 tree? Enableable via Kconfig? Compiled?
Documented for bueller? (Evidence tiers as in DEVELOPMENT_STATUS.)

| Subsystem | Mainline state | Bueller config | DTS status | Gap / unknown |
| --- | --- | --- | --- | --- |
| Platform/clocks | `ARCH_QCOM`, `MSM_GCC_8960` (incl. mmcc-msm8960), RPM (`MFD_QCOM_RPM`, `REGULATOR_QCOM_RPM`) all `y` in baseline | unchanged | DTSI-provided | board regulator values unknown (see DTS) |
| Console serial | `SERIAL_MSM(_CONSOLE)=y` | restated `y` | **not enabled** (pins unknown) | wiki `ttyHSL2` lead only; pinmux TODO |
| eMMC storage | `MMC_ARMMMCI=y` (pl18x SDCC) | unchanged | `&sdcc1 okay`, supplies TODO | vmmc/vqmmc voltages unknown |
| Filesystems/partitions | block/GPT via kernel + userspace | baseline | GPT names verified from stock package | partition *sizes* on 5.2.7.4 units unknown |
| USB host | `USB_CHIPIDEA=y`, EHCI present | unchanged | `&usb1 host` (stock fstab evidence) | HSIC: **no mainline MSM HSIC driver** — internal-QCA6234 bus unresolved |
| Wi-Fi AR6004 | `ATH6KL_USB` (USB ID 0cf3:9374 in table) | **enabled `y`** | no node (USB device) | hw-rev firmware choice (hw1.2/hw1.3 in linux-firmware) |
| Ethernet AR8152-B | `ATL1C` (AR8152 IDs in table) + `PCIE_QCOM` | **both enabled `y`** | PCIe **not enabled** (routing unknown) | perst/supplies/clock wiring TODO |
| GPU Adreno 320.2 | `DRM_MSM=m` baseline; firmware `a300_pm4/pfp.fw` present upstream | unchanged (`m`) | `&gpu okay`, OPP fallback in driver | KGSL: **no mainline driver exists** — MSM DRM is the replacement path (not a gap to fix) |
| Display/HDMI | `DRM_MSM_HDMI=y`, `DRM_FBDEV_EMULATION=y` | restated `y` | connector + MDP→HDMI graph enabled; supplies/HPD TODO | HDCP expectations unknown; CEC wiring to verify in driver |
| Input | EVDEV etc. in baseline | unchanged | none (BT remote is a USB/SMD device) | AR3002 mainline transport undetermined |
| Bluetooth AR3002 | `BT_QCOMSMD=m` exists but targets rpmsg-era SMD, not APQ8064 legacy SMD | **not enabled** | none | transport + pairing unresolved — hardest input item |
| I2C/SPI/GPIO | `I2C_QUP=y`, `SPI_QUP=m`, `PINCTRL_APQ8064=y`, `PINCTRL_QCOM_SSBI_PMIC=y` in baseline | unchanged | gsbi nodes not enabled (board clients unknown) | client devices/pins TODO |
| Regulators | RPM + PMIC drivers present | unchanged | values **not set** (board wiring unknown) | skeleton limitation; copying ifc6410 values would be invention |
| Thermal | `QCOM_TSENS=y`, `THERMAL=y` | unchanged | DTSI node | trip/domain tuning unknown (non-fatal) |
| Audio/QDSP6 | **no APQ8064 machine driver in tree** (`sound/soc/qcom` lacks apq8064; `QCOM_APR` is glink-era) | **not enabled** | none | needs new machine glue + Q6 firmware story — unresolved by design |

## DTS status

Skeleton compiles as-is. Enabled: memory override (2 GiB @ `0x80000000` —
size verified, base from stock boot.img addresses), `&gpu`, `&mdp`,
`&hdmi`/`&hdmi_phy` with connector graph, `&sdcc1`, `&usb1` host.
Deliberately *not* enabled (documented in-file as TODO): PCIe/Ethernet,
serial console, gsbi buses, RPM regulator values, LEDs, audio, BT.
No GPIO numbers, voltages, or interrupt values were invented; every block
is tagged `[V]` verified / `[I]` inherited pattern / `[?]` unknown.
Known skeleton limitations: eMMC may not power without supplies; HDMI
without HPD/supplies may not initialise its PHY path; no console output
device is enabled yet, so even a hypothetically-bootable build would be
blind. These are the G2 work list, not oversights.

## Build commands

```bash
scripts/build-kernel.sh /tmp/hellfireos-kernel v6.6 bueller-dtb   # DTB only
scripts/build-kernel.sh /tmp/hellfireos-kernel v6.6 bueller       # full kernel
scripts/build-kernel.sh /tmp/hellfireos-kernel v6.6 baseline      # generic baseline
scripts/build-kernel.sh /tmp/hellfireos-kernel v6.6 dtb           # ifc6410 smoke DTB
```

## Build results (2026-12-28, audit host)

- `bueller-dtb`: **succeeded** — `qcom-apq8064-bueller.dtb`, 34,037 bytes,
  SHA-256 `d16c91389a76f613ec1ace2d18844d8afcaa7c77cdac30fb6f84994c1cdc9747`;
  decompiled DTB inspected: model/compatible, memory override, GPU/HDMI/
  SDCC/USB `status = "okay"` all present as authored.
- Fragment verification: `CFG80211/ATH6KL/ATH6KL_USB/ATL1C/PCIE_QCOM` all
  `=y` after `olddefconfig` (script-enforced).
- Config comparison vs fresh `multi_v7_defconfig`: delta exactly as tabled
  above (5 additions, CFG80211 m→y, CRC8 + CRYPTO_SHA256 selected).
- Bueller `zImage` (first build, `DRM_MSM=m` config): kernel compilation
  **succeeded** — `Kernel: arch/arm/boot/zImage is ready`, 11,866,624 bytes,
  SHA-256 `842c1f5c8510ea78f5a5b4b576d6118eec3247cb403022e877d8d096efb6cbb7`,
  banner independently verified (`Linux version 6.6.0`, clang 23.1.7);
  `ath6kl_usb.o`, `atl1c_main.o`, `pcie-qcom.o` compiled. The wrapper script
  nevertheless exited 2: it was rewritten on disk *while running* (workspace
  migration), corrupting its tail execution after `make` had already
  succeeded — recorded here because the distinction matters, and the reason
  scripts must not be edited mid-build. Because `DRM_MSM=m`, the MSM/
  Adreno/HDMI objects were not compiled by the `zImage` target at all
  (verified absent), so the fragment now promotes `DRM_MSM=y` and build 2
  (new workspace-aware script, same fragment otherwise) recompiles them:
  Build 2 with the workspace-aware script exited 0 but was a config no-op
  for DRM: `CONFIG_DRM_MSM=y` was demoted back to `m` by `olddefconfig`
  because `QCOM_OCMEM=m`/`QCOM_COMMAND_DB=m` in multi_v7 cap it via `|| =n`
  depends clauses (root-caused with a scratch-config experiment; neither
  feature exists on APQ8064). Fragment corrected to disable both (script
  gained `=n` fragment handling and a `CONFIG_DRM_MSM` verification);
  Build 3 (fragment corrected, same script): **succeeded cleanly**
  (`EXIT=0`, script printed artifact hash): `zImage` 12,222,976 bytes,
  SHA-256 `9f8d12cb6ceabc8283bb7e02877055c66d901c61cf7a5cf77b8334bfbbcc9387`,
  banner re-verified; `msm_drv.o`, `adreno/a3xx_gpu.o`, `hdmi/hdmi.o`
  now compiled into the image. Config delta vs baseline is exactly:
  +ATH6KL/ATH6KL_USB/ATL1C/PCIE_QCOM, CFG80211 and DRM_MSM promoted
  `m→y`, QCOM_OCMEM/QCOM_COMMAND_DB disabled, CRC8/CRYPTO_SHA256
  selected by Kconfig.

## Known limitations

- Compilation ≠ compatibility: no boot, no hardware test, no G1 evidence.
- `multi_v7` carries thousands of unrelated drivers; a trimmed bueller
  config is future optimisation, not Phase-1 scope (baseline-first kept
  the delta auditable).
- Module vs built-in choices (`DRM_MSM=m` baseline) are inherited; a boot
  image will need the initramfs/module story resolved at packaging time.
- `ARM_APPENDED_DTB=y` is already set by multi_v7 (needed later for
  Android boot.img packaging); ATAG-based stock boot is *not* the mainline
  path — mainline expects DTB handoff from the bootloader, which loops
  back to the unsolved G1 acceptance question.

## Remaining unknowns (priority order)

1. G1: any acceptance path for a DTB kernel on defined unit generations.
2. Board wiring: eMMC supplies, HDMI HPD/supplies, PCIe perst/clocks,
   gsbi pin assignments, LED gpios, RPM regulator values.
3. AR3002 Bluetooth transport under mainline; AR6004 hw-revision firmware.
4. QDSP6 audio: machine driver + firmware + codec chain.
5. Which USB instance carries the external port vs the QCA6234 module.

## Next development steps

1. Trimmed-config experiment: derive a minimal bueller config from
   `multi_v7` (faster builds, clearer failures) once S-4 skeleton gaps close.
2. Board-wiring evidence: read-only sacrificial-unit inventory
   ([protocol](read-only-inventory-protocol.md)) + any further teardown/
   FCC exhibit detail for pins/regulators.
3. I-3 completion: `apq8064-mainline` tree at pinned commit — diff its
   APQ8064 board work against this skeleton to avoid duplicate effort.
4. Only through gates G1+G2+G3: serial-console boot attempt (M-2).
