# Shared Hardware Foundation — APQ8064/`bueller`

What HellFireOS (Android) and HellFireCFW (Linux) share: hardware
knowledge, kernel research, and driver evidence. Status labels are
conservative — *compiled* never means *works on hardware*.
Detail: [hardware support matrix](../research/bueller-hardware-support.md),
[board wiring evidence](../research/board-wiring-evidence.md).

| Area | HellFireOS needs | HellFireCFW needs | Shared foundation | Current status |
| --- | --- | --- | --- | --- |
| SoC/clocks/PMIC | APQ8064 platform, RPM regulators | same | DTSI + `MSM_GCC_8960`/`qcom_rpm` drivers compile | Drivers present; board regulator values **Unknown** |
| eMMC (Toshiba 8 GiB, teardown) | by-name partitions, ext4/f2fs-era layout | same storage, ro-root design | mmci pl18x (`MMC_ARMMMCI=y`); GPT names verified | Driver compiles; supplies/voltages **Unknown** |
| Wi-Fi (AR6004 USB, QCA6234XH) | ath6kl + wpa_supplicant + fw/softmac provisioning | ath6kl + wpa_supplicant/NetworkManager + fw | `ath6kl_usb` driver + ID 0cf3:9374; stock fw census done (hw3.0 regular payload; hw1.3 dangling symlinks) | Compiles (`=y`); bus wiring + hw-rev fw choice **Unknown** |
| Ethernet (AR8152-B PCIe) | atl1c for network services | atl1c for primary networking | `atl1c` + `pcie-qcom` compile | Compiles; PCIe routing/perst **Unknown** |
| Display/GPU (Adreno 320.2, HDMI) | Android: KGSL(gralloc/HWC) *or* DRM/Freedreno path | DRM/KMS console → compositor | MSM DRM + Freedreno GLES (open); `a300` fw present upstream | Compiles (`DRM_MSM=y`); Android graphics integration **Unproven** |
| HDMI-CEC | `hdmi_cec` HAL events for remote-less nav | libCEC-style events if driver exists | Stock kernel CEC [V]; mainline MSM HDMI has **no CEC** | **Missing driver** — shared gap |
| Audio (QDSP6, DIT4192 TOSLINK) | `audio.primary` HAL over Q6/APR | ALSA machine driver | Stock firmware inventory (`q6.*`, HALs); mainline: **no APQ8064 machine** | **Missing** — hardest shared gap |
| Input/remote (BT 4.0, CC2560 remote) | HID input stack + keylayouts | evdev HID | Chip IDs identified; transports unresolved | **Blocked** on AR3002 transport (both projects) |
| Bluetooth (AR3002) | BT stack + HID profiles | BlueZ (if transport existed) | Stock WCNSS/SMD + `ar3k` patch files documented | **No mainline path verified** |
| USB host (1× Type-A + internal) | Storage/host for adb etc. | Storage, input devices | ci-hdrc drivers compile; skeleton enables usb1 host | Instance mapping **Unknown**; HSIC driver absent |
| Thermal/power | tsens + cpufreq (Android power HAL) | tsens + systemd/thermald policy | `QCOM_TSENS=y` | Compiles; tuning **Unknown** |
| LEDs | status/error LEDs (stock names verified) | same indicators | Names [V]; gpios [U] | **Unknown wiring** |
| Firmware files | ath6k, softmac (persist), Q6, GPU (KGSL-era), DXHDCP cfg — provenance-tracked | ath6k (+GPU a300 fw for DRM) | Workspace `firmware/` with per-file provenance; stock image census done | Inventoried; mainline-usable subset identified |

## Shared kernel research (single source of truth)

One pinned tree (v6.6) + one baseline (`multi_v7_defconfig`) + one
Bueller fragment (`configs/bueller.config`) + one DTS skeleton
(`dts/qcom-apq8064-bueller.dts`) feed both projects. Divergence happens
in *configuration profiles* (see [kernel-interface-strategy.md](kernel-interface-strategy.md)),
never in hardware facts. Any hardware discovery updates the shared
documents ([device profile](../device/bueller.md),
[hardware support](../research/bueller-hardware-support.md)) once, and
both projects inherit it.

## What remains unknown (shared)

Boot acceptance (G1) · all board wiring values (G2) · AR3002 transport ·
QDSP6 audio machine · HSIC · CEC driver · partition sizes/revisions ·
eMMC/rail specifics. None of these are papered over anywhere in the
project documentation.

## Key sources

Internal (primary analysis): [firmware inventory](../research/firmware-5.2.7.4-inventory.md),
[mainline audit](../research/apq8064-mainline-audit.md),
[hardware support](../research/bueller-hardware-support.md).
External: iFixit teardown + DeviWiki/FCC-derived chip IDs (secondary);
Linux v6.6 tree DTSI/drivers (primary). Full citations in those documents.
