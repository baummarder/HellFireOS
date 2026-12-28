# Development Status — `bueller` Technical Audit

Status snapshot of HellFireOS as of **2026-12-28**. This document began as a
technical audit and is retained as a historical evidence synthesis; later
host-side implementation and feasibility work is recorded in the Phase 1–5
reports and [NEXT_STEPS.md](NEXT_STEPS.md). It distinguishes verified,
reported, experimental, hypothetical, and unknown claims. It does not select
an architecture and does not describe flashing, unlocking, or downgrading steps.

Evidence labels follow the repository convention from the
[README](../../README.md): **Verified** = published specification/documentation,
**Reported** = community/tooling findings not independently verified by this
project, **Experimental** = observed but not yet reproduced, **Hypothesis** =
untested explanation, **Unknown** = not yet established, **Planned** = future
work. Where this audit itself re-read a source on 2026-12-28, the claim is
marked **Audit-verified** with the source named; that still does not mean
HellFireOS has reproduced the result on hardware. **No HellFireOS experiment
on a physical device has taken place.** There is no device in the audit
environment, and no finding below comes from one.

## Bottom line

HellFireOS has host-side implementation artifacts: a pinned kernel build
script, Bueller kernel configuration and DTS skeleton, firmware-analysis
tooling, documentation checks, and Debian armhf package-census tooling. Host
kernel compilation has succeeded, but **no custom kernel or OS has been shown
booting on physical Bueller hardware and no installable system exists**.
The critical unresolved blocker remains **boot acceptance**: no evidence-backed
path from the stock boot chain to a custom kernel/system has been established
for current units. The current partition layout, signing path, fuse state, and
board-level wiring also remain incomplete or unknown. G1/G2/G3 remain NOT
PASSED. The next work should continue to prioritise static, read-only,
off-device evidence and reproducible host tooling; see [NEXT_STEPS.md](NEXT_STEPS.md).

## What was inspected (audit scope and method)

- Repository state at audit start: clean working tree on `main`, tracking
  `origin/main`, remote `https://github.com/baummarder/HellFireOS.git`
  (matches the stated public repository). No uncommitted work existed to
  preserve; nothing was committed, pushed, or discarded by this audit.
- This document's original audit covered the README, roadmap, project/license
  files, and the then-existing device, stock-guide, hardware, firmware, boot,
  architecture, and tools documentation. Its initial file counts and history
  observations are historical, not a description of the current repository.
- The repository has since gained host-side scripts, configuration fragments,
  DTS source, architecture/research reports, a `.gitignore`, and quality
  automation. Current automated checks live in `scripts/check-docs.py`,
  `tests/`, and `.github/workflows/quality.yml`. Proprietary firmware and
  generated inventories remain outside the public repository.
- External sources re-read or probed during this audit (2026-12-28): the
  current English Wikipedia *Amazon Fire TV* page; the Fire TV Bueller
  Toolkit README and its `docs/compatibility.md`; the freedreno community
  wiki Fire TV page (last edited 2014-09-13); mainline Linux v6.6 sources
  (`qcom-apq8064.dtsi`, APQ8064 board DTS inventory, MSM/Adreno driver
  files); Mesa's current Freedreno documentation; linux-firmware file
  presence checks; postmarketOS's 2025-11-17 APQ8064 kernel-removal blog
  post; pmaports GitLab API/redirect checks. The postmarketOS wiki itself
  (both `wiki.postmarketos.org` and its `wiki.nura.eco` successor) returned
  a bot-challenge page to automated fetches in this audit, so wiki-sourced
  claims from earlier passes could **not** be re-verified here and are
  labelled accordingly below.
- Original audit formatting result: 30 relative links resolved, with no
  trailing whitespace or tabs at that time. The current tree is checked by
  `scripts/check-docs.py` and GitHub Actions.

## A. Hardware and platform (`bueller`)

### What is established

| Component | Known specification | Evidence |
| --- | --- | --- |
| Product / codename | Amazon Fire TV 1st generation (2014), codename `bueller`; model `CL1130`, `ro.product.model` = `AFTB` | Verified — Wikipedia; Amazon Developer; toolkit README (Audit-verified statement) |
| SoC | Qualcomm Snapdragon 600, APQ8064T | Verified — Wikipedia infobox, citing published specifications (Audit-verified current page) |
| CPU | Qualcomm Krait 300, quad-core, up to 1.7 GHz, 32-bit ARMv7 | Verified — Wikipedia; toolkit README (Audit-verified) |
| GPU | Qualcomm Adreno 320 | Verified — Wikipedia (Audit-verified). Mainline DTS names the exact variant `qcom,adreno-320.2` (Audit-verified, kernel v6.6 `qcom-apq8064.dtsi`) |
| RAM | 2 GB (LPDDR2 type per Wikipedia) | Verified — Amazon Help for capacity; Wikipedia for LPDDR2 |
| Storage | 8 GB internal, about 4.5 GB user-available | Verified — Amazon Help |
| Video/audio out | HDMI up to 1080p; Dolby Digital Plus 7.1 pass-through | Verified — Wikipedia (Audit-verified) |
| Ports/power | HDMI, USB 2.0, 10/100 Ethernet, 6.25 V/2.5 A adapter | Verified — Wikipedia (Audit-verified) |
| Dimensions/weight | 115 × 115 × 17.5 mm, 281 g | Verified — Wikipedia |
| HDMI-CEC | Basic support reported, keys Up/Down/Left/Right/Select/Play/Pause depending on TV brand | Reported — Kodi wiki community notes; not confirmed by Amazon |

Implications that follow directly: a 32-bit ARMv7 target with 2 GB RAM and a
2014-era Adreno 320. Any userspace plan must live with shrinking upstream
32-bit support, and any GPU plan must use the OpenGL ES Freedreno driver, not
the Vulkan Turnip driver (see §C).

### Conflicting or weak claims — and their resolutions

- **Wi-Fi: Resolved 2026-12-28 — 802.11a/b/g/n, dual-band 2×2, no 802.11ac.**
  The earlier "ac" claim came from Wikipedia's generation-aggregated
  infobox (the second-generation text there does describe ac). FCC-derived
  listings (DeviWiki, FCC IDs `S59-4891`/`PPD-QCA6234`), the iFixit teardown,
  and the stock image itself (`ath6kl_usb.ko`, `qca6234-service`) converge:
  Qualcomm Atheros **QCA6234XH** module (**AR6004** Wi-Fi over USB,
  dual-band 2×2:2, protocols abgn) + AR3002 Bluetooth. The generation-
  conflation hypothesis is confirmed; the device profile is corrected.
  Tier: *Reported-convergent* (FCC exhibits not yet read directly).
- **Bluetooth: Resolved to 4.0 (Reported-convergent).** iFixit specs,
  DeviWiki flags, the Amazon specification table reproduced there
  ("Bluetooth 4.0 HID, SPP" for 1st gen vs. 4.1 for the newer box and 3.0
  for the 1st-gen Stick), and the current Wikipedia infobox all say 4.0 for
  this device; the remote itself carries a TI CC2560 dual-mode
  Classic/LE chip (teardown). The stray "3.0" mirror text is treated as
  superseded (likely Stick confusion). Direct FCC-exhibit reading remains
  a nice-to-have confirmation, not a blocker for planning.
- **As-shipped OS:** Wikipedia's infobox lists Fire OS 5 "Bellini" as
  "Original" for the aggregated product line, while Amazon's specification
  table (reproduced by DeviWiki) lists the 1st generation as shipped with
  Fire OS 3.0 / Android 4.2 (API 17). Recorded as *Reported* (table via
  mirror); units are documented today at Fire OS 5.2.7.4 (see §D).

### Hardware unknowns that block implementation

- Board revisions across production runs, and which peripherals differ
  between them. *Unknown* — no revision source was found in earlier passes
  or this audit.
- External chips **identified 2026-12-28** (teardown + FCC-derived, tier
  *Reported*): Wi-Fi/BT module QCA6234XH (AR6004 USB Wi-Fi + AR3002 BT);
  Ethernet Atheros **AR8152-B** PCIe (note: upstream mainline support for
  AR8152 lives in `atl1c`, while stock loads a downstream `alx.ko` — the
  driver-family mapping needs care, see [mainline audit](apq8064-mainline-audit.md));
  audio path includes TI `DIT4192` TOSLINK transmitter; PMIC PMM8920;
  PCIe clock Pericom PI6C557. Remaining unknown in this group: the analog
  audio codec (if any) behind the QDSP6 DSP, and board-revision variation
  of any of the above.
- eMMC part identified for the teardown unit: Toshiba `THGBM5G6A2JBAIR`
  8 GiB (*Reported*); RAM Samsung `K3PE0E00QM-CGC2` LPDDR2-533. Unit health
  across the surviving fleet remains *Unknown*.
- Debug UART presence/usability on current revisions. The 2014 freedreno
  wiki reports soldering a 1.8 V UART (`console=ttyHSL2,115200`) — *Reported,
  single 2014 source*; presence on later revisions is *Unknown*.

## B. Boot architecture

### What can be stated today

- The device runs a locked historical Qualcomm boot chain on an Android 5.1.1
  base. *Reported* — toolkit README and `docs/compatibility.md` (both
  Audit-verified as statements; underlying mechanism not primary-sourced).
- **Partition names (Reported, 2014).** The freedreno wiki (edited
  2014-09-13) publishes a `gdisk -l /dev/mmcblk0` listing from a 2014 unit:
  a 7.3 GiB GPT with 20 partitions — `persist` 8 MiB, `goldpersist` 8 MiB,
  `modem` 16 MiB, `sbl1` 128 KiB, `sbl2` 256 KiB, `sbl3` 512 KiB, `tz`
  512 KiB, `rpm` 512 KiB, `aboot` 1024 KiB, `boot` 10 MiB, `recovery`
  10 MiB, `diag` 32 MiB, `splash480p` ~1.2 MiB, `splash720p` ~2.7 MiB,
  `splash1080p` 6 MiB, `ssd` 8 KiB, `misc` 1024 KiB, `system` 768 MiB,
  `cache` 768 MiB, `userdata` ~5.7 GiB. The wiki also reports that the
  bootloader (`lk`, i.e. `aboot`) appears to select partitions by name.
  This is the only concrete partition layout found anywhere in the research
  so far, and the repository previously did not record it. It is a **single
  2014 unit on an unknown (presumably 51.1.x-era) build**: whether the same
  layout/sizes hold on Fire OS 5.2.7.4 units or other board revisions is
  *Unknown*. This document deliberately does not reproduce the wiki's
  repartitioning commands (see the repository safety rule).
- **Inferred chain (Hypothesis).** The partition names fit the usual
  APQ8064/MSM8960 sequence SBL1 → SBL2 → SBL3 → TZ/RPM → `aboot` (LK) →
  `boot`/`recovery`. The order, which stages verify signatures, and where
  the fuse policy is enforced have **not** been established from primary
  sources for this device. No verified stage-by-stage boot diagram exists
  yet, and none should be drawn as fact.
- **Downgrade barrier (Reported).** Community reporting from 2014–2015
  (AFTVnews, SlashGear, XDA) describes stock 51.1.4.1 as the update whose
  kernel service blows an eFuse when an older bootloader is used, after
  which downgrade is impossible; 51.1.4.0 is named the last downgradable
  build, in two distinct variants (`514006420`, `514005520`). The toolkit's
  `docs/compatibility.md` repeats this — and this audit located and read
  that file (HTTP 200), correcting earlier "file not located" caveats in
  the device profile and boot notes. The repeats are still secondary:
  the fuse mechanism and per-unit fuse state have no Amazon or hardware
  primary source in this repository. *Reported*, mechanism *Unknown*.
- **Bootloader generations (Reported).** 2014–2016 public unlock work
  targeted generation 51.1.0.2. The freedreno wiki (2014) attributes the
  historical bypass to CVE-2014-0973 (incomplete signature parsing in boot
  image authentication) — a previous-pass omission this audit now records.
  Either way, those reports concern old generations; there is **no evidence
  any of it applies to units that have run 51.1.4.1+**, and the tested
  toolkit unit (5.2.7.4) has no established fastboot/EDL flashing interface
  at all (`adb reboot edl` returned to normal Lab126 USB ADB — *Reported*,
  toolkit `compatibility.md`, Audit-read).
- eMMC chip-off/ISP access is documented by hardware hackers (2015
  write-ups). *Reported.* As all sources agree, physical access alone
  neither creates a compatible image nor undoes a fused policy.

### Missing boot information (the actual research backlog)

1. Partition layout/sizes and writability on 5.2.7.4 units and across
   revisions (the 2014 table above is a lead to confirm, not a spec).
2. Whether the `aboot` stage accepts any custom signed image, what the
   signing authority/keys are, and whether the stock update package's
   signatures reveal the acceptance path. *Unknown.*
3. Whether fuse/rollback state can be **read** without changing it, and by
   what mechanism. *Unknown* — and until this is answered, no unit should
   be experimented on.
4. Stock recovery behaviour on 5.2.7.4 and trustworthy recovery images.
   *Unknown.*
5. Mapping of hardware revisions ↔ bootloader generations ↔ update
   history, i.e. whether any non-fused units plausibly remain identifiable.
   *Unknown.*

Static evidence that could answer parts of 1–2 without touching a device:
the official Fire OS 5.2.7.4 update package (`META-INF` signatures, partition
images, `build.prop`, recovery/rootfs contents) and the stock `boot.img`
(kernel version string, config, appended DTB if present). No such package
has been inventoried in this repository yet (see §D and NEXT_STEPS I-1/S-1/S-2).

## C. Kernel and drivers

### Stock kernel

- Fire OS 5.2.7.4 is Android 5.1.1 / API 22 (*Verified* — Amazon Developer
  Fire OS overview; toolkit README/compatibility statements Audit-read):
  a pre-Treble device, so generic system images do not apply, and no
  official LineageOS `bueller` build exists (*Verified as toolkit/README
  statements*).
- **Stock kernel identified (measured 2026-12-28 from the official update
  package, see [firmware inventory](firmware-5.2.7.4-inventory.md)):**
  Linux **3.4.0-perf** (gcc 4.8, SMP PREEMPT, built 2021-08-10),
  `CONFIG_MACH_APQ8064_BUELLER=y`, ATAG-based (`tags_addr` set, no FDT
  anywhere in the image, `CONFIG_USE_OF` unset). There is **no stock DTB
  to extract** — board description must be reconstructed from the IKCONFIG
  (4,038 lines, extracted), board-file-era sources, and chip identification.
  Stock driver families: FB_MSM/MDP40 + KGSL (not DRM), QDSP6 audio,
  WCNSS-SMD Bluetooth, `ath6kl_usb` WLAN module, `alx` Ethernet module.

### Phase 1 bueller-targeted build (2026-12-28, host-only)

A Bueller-specific configuration and DTS skeleton now exist and compile:
`configs/bueller.config` (measured delta over `multi_v7_defconfig`:
ATH6KL/ATH6KL_USB/ATL1C/PCIE_QCOM enabled, CFG80211 promoted to `y`) and
`dts/qcom-apq8064-bueller.dts` (34,037-byte DTB; memory/GPU/HDMI/eMMC/USB
enabled from documented evidence, board wiring for supplies/pins/PCIe/
serial/LEDs/audio explicitly TODO with no invented values). Full matrix,
commands, and limitations: [kernel bring-up](bueller-kernel-bringup.md).
Mainline still has no APQ8064 ASoC machine driver, no MSM HSIC host
driver, and no established AR3002 transport on this SoC — those remain
open gaps, now enumerated rather than assumed. Per-component driver
audit (exists/Kconfig/compiles/integration): [hardware support](bueller-hardware-support.md).
Phase-2 correction worth noting: baseline `DRM_MSM=m` silently excludes
MSM/Adreno/HDMI objects from `zImage` builds, and `QCOM_OCMEM=m`/
`QCOM_COMMAND_DB=m` cap it via `|| =n` deps — the fragment now promotes
`DRM_MSM=y` and disables both (verified by clean rebuild). Development
data now also lives in the permanent workspace `~/Development/HellFire/`
(sources/builds/artifacts/firmware-with-provenance/downloads/logs);
`/tmp/opencode/hellfireos` retained as pre-migration copy.

### Phase 3 boot-safety research (2026-12-28, paper only)

Boot-chain/acceptance evidence map, signing safety case (four-layer
distinction: integrity ≠ authenticity ≠ acceptance ≠ trust state),
fuse-readability study (conclusion: **no safe bueller fuse read
established**; qfprom driver/register existence does not imply stock
readability), and board-wiring evidence table (everything electrical
still Unknown) are recorded in [boot-chain-acceptance.md](boot-chain-acceptance.md),
[signing-safety-case.md](signing-safety-case.md),
[fuse-readability-study.md](fuse-readability-study.md), and
[board-wiring-evidence.md](board-wiring-evidence.md). Gates G1/G2/G3 are
all **NOT PASSED** ([BOOT_SAFETY_GATES.md](BOOT_SAFETY_GATES.md)).

### Phase 4 system architecture (2026-12-28, design only)

HellFireOS (Android) and HellFireCFW (Linux) are now documented as two
separate projects over the shared hardware/kernel foundation:
[system overview](../architecture/system-overview.md),
[HellFireOS/Android](../architecture/hellfireos-android-architecture.md)
(stock-matching AOSP 5.1 → 7.1 → 10/11-on-3.4 precedents via flo/flox
evaluated; modern-AOSP-on-mainline rejected for now),
[HellFireCFW/Linux](../architecture/hellfirecfw-linux-architecture.md)
(Debian armhf vs Arch Linux ARM armv7 vs minimal custom rootfs —
Debian lowest-risk on paper, minimal rootfs realistic first step),
[shared hardware](../architecture/shared-hardware-foundation.md),
[kernel interface strategy](../architecture/kernel-interface-strategy.md)
(profiles proposed, none applied), and
[build infrastructure](../architecture/build-infrastructure.md).
No Android base or distro is chosen; G1–G3 still block all device work.

### Phase 5 host feasibility (2026-12-28)

Three host-only investigations completed: **vendor-blob manifest**
(248 components from the stock image incl. modem-partition firmware;
per-file stock-image licensing metadata is unavailable, but specific
upstream files were hash-matched and their vendor redistribution terms
recorded; see [vendor-blob-manifest.md](vendor-blob-manifest.md)).
The manifest also corrected the AR6004 inventory: the regular stock payload
is hw3.0 while hw1.3 entries are dangling symlinks. **Kernel reproducibility**
(fresh output dir, exit 0, identical config hash/size, zImage differs in
exactly 41 decompressed bytes = UTS_VERSION timestamp/build-number,
GNU build-id, and initramfs cpio mtimes; see
[kernel reproducibility](kernel-reproducibility.md)). **Debian armhf census**
tooling was added, but the original Profile A/B installed-size estimates
were withdrawn after identifying a folded-field parser bug. The corrected
parser is unit-tested; new size totals require a rerun and comparison with
debootstrap/mmdebstrap. See [Debian census](debian-armhf-rootfs-census.md).
No storage feasibility conclusion is currently supported by a validated
package closure; partition decisions remain gated.

### Mainline Linux (Audit-verified this pass)

- The APQ8064 SoC device tree exists in mainline: kernel v5.15 at
  `arch/arm/boot/dts/qcom-apq8064.dtsi`, reorganised to
  `arch/arm/boot/dts/qcom/qcom-apq8064.dtsi` by v6.6 (both paths checked).
  In v6.6 the DTSI defines, among others: an Adreno node
  `compatible = "qcom,adreno-320.2"`, an HDMI transmitter
  (`qcom,hdmi-tx-8960`), two DSI controllers (`qcom,apq8064-dsi-ctrl`),
  MDP IOMMUs, PM8921 power/GPIO, USB host controllers, and SDCC eMMC/SD
  controllers — with 34 nodes `status = "disabled"` and none enabled,
  i.e. a board file is expected to enable what the board wires up.
- Mainline **board** DTS files for APQ8064 in v6.6 (kernel.org tree listing
  checked): `qcom-apq8064-asus-nexus7-flo`, `qcom-apq8064-cm-qs600`,
  `qcom-apq8064-ifc6410`, `qcom-apq8064-sony-xperia-lagan-yuga`. **There is
  no `bueller` board DTS in mainline.** Those four boards are templates,
  not compatibility evidence for this board.
- Graphics: Mesa's current Freedreno documentation states the GLES/GL
  driver covers Adreno 2xx–6xx, while the Vulkan Turnip driver is 6xx-only
  with no plans for a5xx or earlier (Audit-verified). So for Adreno 320 the
  relevant userspace driver is Freedreno GLES3, and the kernel side is the
  mainline MSM DRM driver. linux-firmware currently ships `qcom/a300_pfp.fw`
  and `qcom/a300_pm4.fw` (presence Audit-verified) and no `a320_pfp.fw`
  (404) — which firmware the 320.2 needs is *Unknown* (NEXT_STEPS I-2).
  Whether display + GPU + HDMI work together on this board under mainline
  is *Unknown*.
- postmarketOS (renamed **Nura** in 2026; old GitLab URLs redirect —
  Audit-verified) **removed its downstream APQ8064 fork kernel in
  November 2025** in favour of shared mainline kernels
  (`linux-next`/`linux-stable`/`linux-lts`), pointing remaining work at
  the `apq8064-mainline` tree (based on v5.10), a shared `apq8064` branch,
  and upstreaming — *Verified from the project's own blog post, Audit-read*.
  The device category previously recorded `amazon-bueller` "Booting: No";
  that page could not be re-fetched in this audit (bot challenge), so the
  "Booting: No" claim stands as *Reported from an earlier pass*, not
  re-verified. Direct GitLab API checks for `device-amazon-bueller` under
  pmaports `device/main` and `device/testing` returned 404 in this audit
  (a control path also 404'd, so treat "no package there" as indicative,
  not proven).

### Historical community kernel (the only `bueller` kernel lead)

- The freedreno wiki (2014) links a `firetv-drm` branch in
  `freedreno/kernel-msm` and a `bueller_rob_defconfig`. This audit verified
  both are still reachable on GitHub, and the branch `Makefile` identifies
  **Linux 3.4.0**. So a 2014 downstream tree with a `bueller` config exists
  (*Verified reachable*). Its defconfig (3,644 lines, Audit-read) targets
  `CONFIG_MACH_APQ8064_BUELLER=y` with `CONFIG_DRM_MSM=y` (+FBDEV),
  built-in `CONFIG_ATH6KL_USB=y`, and WCNSS-SMD Bluetooth — i.e. a
  DRM/KMS-oriented config, unlike stock's FB_MSM/KGSL. Whether that tree
  ever booted the board beyond early stages, and its modern relevance, are
  *Unknown* (no boot logs in the research). The same wiki reports (2014, *Reported*)
  that `bueller` Q6 audio firmware differs from the similar IFC6410 board
  and references ALSA UCM files for a `bueller-snd-card`; neither was
  re-verified against current sources.
- No other `bueller` kernel work has been verified. In particular, nothing
  in this repository establishes that *any* non-stock kernel has booted
  this board to userspace.

### Driver-level summary

| Subsystem | Stock (Fire OS 5.2.7.4) | Mainline / community today | Gap |
| --- | --- | --- | --- |
| CPU/PMIC/clocks | Works (shipping product) | DTSI nodes present (Krait SAW, PM8921) — Audit-verified | Board enablement unknown |
| GPU (Adreno 320) | KGSL downstream (`CONFIG_MSM_KGSL`) — measured from IKCONFIG | MSM DRM + Freedreno GLES 2xx–6xx; firmware settled = `a300_pm4/pfp.fw` (see [mainline audit](apq8064-mainline-audit.md)) | Board-level boot/display unproven |
| Display/HDMI | FB_MSM MDP40 + HDMI panel with kernel CEC support — measured | HDMI-TX + DSI + MDP nodes in DTSI — Audit-verified | Which path the board uses for HDMI; HDCP expectations unknown |
| Audio | QDSP6 (`CONFIG_MSM_AUDIO_QDSP6`), `audio.primary.mpq8064` HAL — measured | Q6/APR complexity; 2014 firmware/UCM lead only | Codec + Q6 firmware for `bueller` unknown |
| USB | MSM OTG + EHCI (`CONFIG_USB_EHCI_MSM`); ath6kl over USB — measured | SoC `qcom,ci-hdrc` nodes in DTSI — Audit-verified | Board wiring/role unknown |
| Storage | eMMC internal (`CONFIG_MMC_MSM` SDC1) — measured | SDCC nodes in DTSI — Audit-verified | eMMC part unknown |
| Ethernet | `alx.ko` loaded by ramdisk `set_eth_mac.sh` with MAC params — measured; chip AR8152-B PCIe (teardown) | No Ethernet node in DTSI; upstream `atl1c` covers AR8152 device IDs (Audit-verified grep, v6.6), upstream `alx` covers AR816x/17x | PCIe routing/enablement in board DTS unknown |
| Wi-Fi | `ath6kl_usb.ko` (`wlan.ko` symlink), `ath6kl-service` — measured; chip AR6004 in QCA6234XH (teardown/FCC-derived) | Mainline `ath6kl_usb` driver family exists (Audit-verified file present, v6.6) | Board USB routing for the module unknown; firmware files for AR6004-USB to confirm |
| Bluetooth/input | WCNSS-SMD transport + `btremoted` service; `hdmi_cec.msm8960` HAL — measured; BT 4.0, chip AR3002 (teardown/FCC-derived), remote TI CC2560 | Mainline path depends on AR3002 transport (USB/UART/SMD variants differ) | Pairing protocol under non-stock userspace unknown |

## D. Firmware and software

### What has actually been analysed

Documentation, not binaries. The repository contains original summaries of
the XDA temporary-root thread and the Fire TV Bueller Toolkit, attributed
*Reported* throughout. This audit re-read the toolkit README and
`docs/compatibility.md` in full and confirms the summaries in
[firmware.md](firmware.md) and the
[stock guide](../guides/stock-fire-os.md) match those sources on: exact tested build
(Fire OS 5.2.7.4, Android 5.1.1, API 22, incremental `656639420`,
`AFTB`/`bueller`, pinned `run-as` SHA-256); Dirty COW (CVE-2016-5195)
overlay of `/system/bin/run-as` giving temporary root until reboot with no
partition writes; SELinux blocking staged scripts from `/data/local/tmp`;
Fire OS HomeStarter requiring `com.amazon.tv.launcher` to stay *enabled*
to finish boot; FTVLaunchX accessibility interception rejected by this
build's authorizer; one global ADB switch; and Projectivy 4.36 / Aurora
Store 4.7.5 as the last API-22-compatible releases. All of these remain
**single-tested-unit Reported** findings from the toolkit authors — HellFireOS
has not reproduced any of them.

### What has not been analysed (available static evidence)

- **Done (2026-12-28):** the official Fire OS 5.2.7.4 update package was
  inventoried off-device — SHA-256, Lab126 signing certificate, partition
  image inventory with hashes, block-OTA system reconstruction, and
  updater partition mapping. See
  [firmware inventory](firmware-5.2.7.4-inventory.md) and
  `scripts/inventory_update.py` / `scripts/apply_transfer.py`.
- **Done (2026-12-28):** stock `boot.img` analysis — kernel banner
  (3.4.0-perf), full IKCONFIG extraction, command line, ramdisk inventory
  (`fstab.qcom`, init services); no appended DTB exists to extract.
  A standalone `recovery.img` is not part of the update package.
- Any `aboot`/SBL/TZ/RPM binaries: strings, signature-verification surface,
  version identifiers per generation. (Analysis only — no redistribution;
  Amazon firmware is proprietary and HellFireOS policy already forbids
  redistributing it.)
- On-device read-only inventory of a sacrificial unit (`getprop`,
  `/proc/partitions`, block-device layout, `df`) to confirm or refute the
  2014 GPT table on a 5.2.7.4 unit. Not yet done anywhere in this project.

The stock-modification line of research is now well summarised and has hit
its ceiling: temporary root + debloat + launcher replacement on the
untouched stock system. It answers "what does the device run today" and
provides **no** bootable alternative, unlock, or persistent root — a point
the existing docs state correctly.

## E. OS architecture options (no selection justified)

The existing [architecture note](../architecture/hellfireos-architecture.md)
lists three approaches that mix two independent axes — *how alternative code
gets accepted by the boot chain* and *which kernel/userspace runs*. The table
below reframes them as the three coherent strategies usually discussed,
keeping the axes separate. **No option is selectable yet**: every one of them
except stock-modification depends on the unanswered boot-acceptance question
(§B), and picking now would be deciding without evidence.

| Approach | Advantages | Disadvantages | Prerequisites | Missing information | Main risks |
| --- | --- | --- | --- | --- | --- |
| **1. Stock-based** (keep Fire OS kernel/userspace contract; debloat, replace launcher/services over permitted paths) | Only path demonstrated on real hardware today (toolkit, single unit); no boot-chain change; recovery stays stock | Ceiling already reached: temporary root only, no partition writes, depends on one exact build's `run-as`/kernel behaviour; not an ownable OS — Amazon components remain boot-critical (HomeStarter/launcher coupling) | None beyond a test unit on the exact build | Whether tooling survives other 5.2.7.4-identical units; package keep/remove boundary on other revisions | Build fragility; control path loss if packages/ADB mishandled; security surface of a 2016 exploit kept in the loop |
| **2. Android-based** (custom AOSP/Lineage-style userspace on a 3.4-era downstream APQ8064/MSM8960 kernel, cf. phone ports for flo/mako/yuga) | Keeps Android app ecosystem, HAL model, and the stock kernel/driver contract *if* one can be booted; phone boards on the same SoC family had real Android ports historically (*Reported*, general knowledge — not verified for `bueller` in this audit) | 3.4 downstream trees are a decade stale; pre-Treble, no GSI; no official `bueller` build and no verified `bueller` device tree/vendor blobs; huge bit-rot and security debt | A boot acceptance path (signed/bootable custom `boot.img`) **or** a usable stock-kernel contract; recovered vendor blobs/DTB for this board | Entire board layer: DTS/DTB, HALs (display, audio/Q6, Wi-Fi/BT chips), SELinux policies for replacement services | Brick risk if acceptance is misunderstood; unmaintainable fork; blob licensing varies per component |
| **3. Mainline Linux** (mainline kernel + postmarketOS/Nura-style or generic Linux userspace, Mesa Freedreno GLES) | Upstream-maintained drivers (MSM DRM, PM8921, delegates in DTSI Audit-verified); modern security/base system; postmarketOS's 2025 move *to* mainline APQ8064 kernels validates the direction for the SoC family; no vendor blobs for GPU/display path in principle | No `bueller` board DTS in mainline; external chips (Wi-Fi/BT/Ethernet/audio) unidentified; 32-bit ARMv7 userspace shrinking; Android-app compatibility lost; TV UX (remote/CEC, compositor) to build | Same boot acceptance path; a new board DTS; identified peripheral chips with drivers | Board wiring (which DTSI nodes to enable, regulators, pins), chip identities, Q6 audio firmware story, input pairing protocol | Long bring-up (serial console → display → input is a project, not a weekend); possible dead ends if a chip has no mainline driver |

A fourth, hybrid shape — mainline kernel with an Android userspace (or
vice versa) — is technically conceivable (*Hypothesis*, not assessed
anywhere yet) and is another reason not to lock the kernel and userspace
choices together prematurely. The decision gate is evidence, not preference:
(1) a demonstrated boot-acceptance path or a proven stock-contract boundary,
(2) stock DTB/kernel extraction describing the real board, (3) chip
identities for the four external peripherals. Until those exist, all three
rows remain hypotheses to evaluate, exactly as the architecture note says.

## Contradictions and corrections found in this audit

Resolved by small edits accompanying this audit (see git diff):

1. [ROADMAP](../../ROADMAP.md) stage 2 said "Not started" while
   [boot-process.md](boot-process.md) already contained reported findings
   (eFuse, generations, EDL test). Stage 2 is **In progress**; its exit
   criteria are unmet. No roadmap goal was removed.
2. [USED_PROJECTS.md](../../USED_PROJECTS.md) still said "Check upstream"
   for the Dirty COW helper and postmarketOS notes licenses, while
   [third-party-tools.md](../tools/third-party-tools.md) (newer) had
   resolved them. Aligned to the newer, verified statements.
3. Device profile and boot notes said the toolkit's compatibility notes
   file was "not located"; it exists, resolves, and was read. Caveats
   updated; the eFuse/EDL/eMMC claims sourced to it remain *Reported*.
4. Wi-Fi "802.11ac (2×2 MIMO)" was labelled Verified for `bueller`; the
   current Wikipedia generation texts suggest conflation with generation 2.
   Downgraded to Conflicting with the hypothesis recorded (§A) — and then
   resolved the same day when FCC-derived sources identified the module (§A).
5. `bueller` defconfig naming: the actual file is `bueller_rob_defconfig`
   in the reachable Linux 3.4.0 `firetv-drm` branch (§C) — previously
   paraphrased as unverified. Updated in device/boot/hardware notes.
6. "Exact partition layout: Not documented yet" understated the 2014
   published GPT table. Now recorded as Reported-single-unit, with
   5.2.7.4 applicability Unknown (§B).
7. Hardware notes cited the APQ8064 DTSI as "Reported — patch threads".
   Upgraded: mainline presence Audit-verified for specific kernel
   versions/paths, with the no-`bueller`-board-DTS finding added (§C).
8. The architecture note's research question 3 pointed at the device
   profile for the mainline-DTSI claim, which the profile does not contain.
   The pointer now goes to the audit findings/hardware notes.

Noted but **not** changed (record for future passes):

- The postmarketOS "Booting: No" and `amazon-bueller` wiki claims could not
  be re-fetched in this audit (bot challenge on both wiki domains). They
  remain earlier-pass statements; re-verification is a named task.
- Evidence taxonomy weakness: the single label **Verified** currently covers
  both manufacturer/kernel primary sources and secondary sources (Wikipedia,
  a toolkit README describing one unit). Future passes should distinguish
  primary vs. secondary within "Verified" (NEXT_STEPS I-6).
- [USED_PROJECTS.md](../../USED_PROJECTS.md) and
  [third-party-tools.md](../tools/third-party-tools.md) duplicate the same
  project index and have already drifted once (item 2 above). One should
  become the canonical index and the other a pointer; not restructured in
  this audit to keep the change minimal.
- postmarketOS was renamed Nura (2026) and pmaports moved to
  `gitlab.nura.eco`. Old links redirect (Audit-verified 308), so they still
  work; naming in the tools index was annotated, not rewritten.

## Biggest unresolved technical questions (ranked)

1. **Boot acceptance:** Is there *any* path — signature, signing service,
   exploitable-but-safe-on-a-sacrificial-unit route, or recoverable old
   generation — by which non-stock code boots on a defined subset of
   `bueller` units? Everything depends on this; today the answer is
   "unknown, with strong reported evidence against downgrade routes."
2. **Fuse state:** Can the post-51.1.4.1 fuse condition be read non-
   destructively per unit? Without this, units cannot even be classified.
3. **Board description:** Peripheral chips are now identified (§A), but board
   revisions, regulators/pins/wiring, and partition layout on 5.2.7.4 units
   remain open. There is **no stock DTB** (§C) — reconstruction must come from
   config + templates + read-only on-device inventory.
4. ~~**Stock kernel identity**~~ **Resolved 2026-12-28:** Linux 3.4.0-perf,
   board-file/ATAG (no DTB), IKCONFIG extracted (see §C/§D). Remaining
   sub-question: board-file-era pin/regulator values, which live in compiled
   board data rather than a DTB.
5. **Input without Amazon:** Bluetooth remote pairing protocol/version and
   HDMI-CEC behaviour under a non-stock userspace.
6. **Display without Android:** HDMI path (vs. DSI, which this HDMI-only
   box presumably does not expose), modes, and HDCP expectations.
7. **Recovery guarantee:** a documented, tested way back to stock that can
   never strand the only copy of original firmware. The repository's
   existing rule — no flashing instructions before primary-source answers —
   remains in force.

## Repository health notes

- Safety posture is good and should be kept: no flashing/unlock/downgrade
  instructions anywhere, clear separation between stock modification,
  temporary root, and HellFireOS, and honest "nothing is completed" roadmap
  language (now with stage 2 corrected).
- All internal links resolve (30/30 checked). External links spot-checked
  in this audit resolve or redirect (toolkit files, kernel.org, Mesa,
  GitHub wiki/branches, GitLab renames); the postmarketOS wiki is
  bot-challenge-blocked for non-browser agents, which affects automated
  re-verification, not necessarily human readers.
- Executable validation now exists: Python parser unit tests, a Markdown
  link/format checker, and a GitHub Actions workflow run on pushes and pull
  requests. The checks do not replace host kernel builds or a real rootfs
  installation test.

## Audit sources (re-read 2026-12-28)

- Repository files and git history listed under "What was inspected".
- <https://en.wikipedia.org/wiki/Amazon_Fire_TV> (current page; infobox and
  generation texts disagree with each other — see §A).
- <https://github.com/Delitants/firetv-bueller-toolkit/blob/main/README.md>
  and <https://github.com/Delitants/firetv-bueller-toolkit/blob/main/docs/compatibility.md>
  (both HTTP 200, read in full).
- <https://github.com/freedreno/freedreno/wiki/FireTV> (last edited
  2014-09-13; partition table, kernel branch/defconfig, audio, UART,
  CVE-2014-0973 attribution).
- Mainline Linux v6.6 tree listing for APQ8064 board files and
  `arch/arm/boot/dts/qcom/qcom-apq8064.dtsi`; `bueller_rob_defconfig` and
  branch `Makefile` (Linux 3.4.0) in `freedreno/kernel-msm@firetv-drm`.
- <https://docs.mesa3d.org/drivers/freedreno.html> (GLES 2xx–6xx; Turnip
  6xx-only).
- linux-firmware presence checks: `qcom/a300_pfp.fw`, `qcom/a300_pm4.fw`
  present; `qcom/a320_pfp.fw` absent.
- <https://postmarketos.org/edge/2025/11/17/apq8064-kernel-removed/>
  (APQ8064 fork kernel removed, shift to mainline kernels) and GitLab
  redirect/API probes for pmaports (`gitlab.postmarketos.org` →
  `gitlab.nura.eco/nura/pmaports`).
- Official Fire OS 5.2.7.4 update package (FTVDB metadata record for build
  656639420; MD5 `9d6381af3959c53032be5ebf5be4b862` matches the record):
  full static inventory in [firmware inventory](firmware-5.2.7.4-inventory.md).
- iFixit *Amazon Fire TV Teardown* and DeviWiki *Amazon Fire TV (CL1130)*
  (FCC-derived chip identifications used in §A).
- Mainline audit script output (`scripts/audit_apq8064.py`), Mesa current
  documentation, and host kernel-build logs (defconfig, APQ8064 DTB and
  full `zImage` verified built with clang; see
  [mainline audit](apq8064-mainline-audit.md)).

Companion document: [NEXT_STEPS.md](NEXT_STEPS.md) — prioritised,
evidence-based development plan with explicit gates.


## Repository maintenance update — 2026-12-28

The repository now includes a Python quality workflow and tests for the Debian
armhf census parser. The parser was corrected to join Debian control-file
continuation lines and to handle dependency alternatives, version-expression
commas, architecture filtering, Pre-Depends, and virtual Provides. Its output
is still an estimate: it does not evaluate version constraints, does not
implement APT's full candidate-selection/architecture rules, and omits
Recommends. The old 111.8 MiB / 152.5 MiB figures must therefore be treated as
**superseded, unverified estimates** until the corrected script is run against
the exact archived index and compared with debootstrap/mmdebstrap.
