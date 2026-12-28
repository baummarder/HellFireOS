# HellFireOS Architecture — Android for `bueller`

Design study (2026-12-28), off-device. HellFireOS means an **Android**
system (framework/ART/Bionic/APK ecosystem) — not a Linux distribution.
Gates G1–G3 remain NOT PASSED ([../research/BOOT_SAFETY_GATES.md](../research/BOOT_SAFETY_GATES.md));
nothing here is bootable or claimed to boot. Evidence: stock package
inventory, stock IKCONFIG/modules, sibling-device precedents, AOSP docs.

```mermaid
flowchart TD
    APPS["Apps (APK)<br/>TV launcher · media · settings"]
    FW["Android framework + system services<br/>WMS · AMS · PM · audio policy"]
    ART["ART runtime + Bionic libc"]
    HAL["HALs: gralloc · hwcomposer · audio · BT/Wi-Fi · sensors"]
    AND["android init · logd · ueventd · SELinux"]
    KERN["Kernel contract<br/>binder · KGSL or DRM · QDSP6 · ath6kl_usb"]
    HW["APQ8064 hardware<br/>Adreno 320 · QCA6234 · AR8152-B · HDMI"]
    APPS --> FW
    FW --> ART
    FW --> HAL
    ART --> KERN
    HAL --> KERN
    AND --> KERN
    KERN --> HW
```

## Stock starting point (Verified from the official package)

Fire OS 5.2.7.4 = Android 5.1.1 (API 22), kernel 3.4.0-perf (board-file,
ATAG boot, SELinux enforcing), ART-era userspace (`zygote32`, dex2oat
props), FB_MSM+KGSL graphics, QDSP6 audio (`mpq8064` HAL), WCNSS-SMD
Bluetooth (`btremoted`), ath6kl_usb Wi-Fi, alx Ethernet, `hdmi_cec.msm8960`
HAL. Amazon coupling: HomeStarter requires the stock launcher enabled to
complete boot (toolkit-reported) — any replacement userspace must break
or satisfy that coupling deliberately, not accidentally.

## Candidate bases

| Candidate | Kernel contract | Hardware support today | Vendor blobs needed | Verdict |
| --- | --- | --- | --- | --- |
| **AOSP 5.1.1** (API 22) | Stock 3.4 downstream + KGSL/FB_MSM (matches stock exactly) | Everything stock supports, by construction | Full matching set from stock image: gralloc/hwcomposer/copybit `msm8960`, KGSL userspace, `audio.primary.mpq8064`, sensors, `hdmi_cec`, ath6kl fw, Q6/fw bins | **Most plausible starting point.** Smallest delta; learns the vendor stack. Ceiling: API-22 app ecosystem is frozen (toolkit evidence: current Projectivy/Aurora already at their last API-22 releases); 2015-era security posture |
| **Android 7.1-class** (LineageOS 14.1 generation) on 3.4 downstream | Same 3.4/KGSL contract, newer framework | Precedent: flo (MSM8960T Nexus 7) officially reached 14.1 on its 3.4 kernel (*Verified*, LineageOS wiki) | Same blobs as 5.1, forward-ported HAL glue (gralloc/HWC API changes 5→7) | **Plausible step 2.** Better app compat (API 25), still old. flo peripherals differ (Broadcom Wi-Fi, touch panel) — bueller HAL list is its own |
| **Android 10/11-class** (LineageOS 17.1/18.1 generation) on 3.4 | 3.4 kernel with legacy-HAL adaptation effort | Precedent: flox (repartitioned flo) previously supported 17.1/18.1 on the same 3.4 kernel (*Verified*, now unmaintained) | As above plus larger framework/HAL shim work (binderized-HAL expectations vs legacy HALs, Treble-era assumptions on a pre-Treble kernel) | **Possible but expensive.** Proves Android 10/11 userspace can run on MSM8960-family 3.4 (sibling device, unlocked bootloader — bueller differs). Only worth it if G1 leaves us on downstream kernel long-term |
| **Modern AOSP (12+) on mainline kernel** | Mainline 6.6 + DRM/Freedreno + ALSA | **Blocked today**: no APQ8064 audio machine driver, no AR3002 BT transport, no CEC in MSM HDMI, Android gralloc/HWC over DRM/A320 unproven, KGSL vendor stack abandoned | Freedreno (open) for GPU; audio/BT/CEC would be new driver work | **Implausible now.** Revisit only if mainline gaps close. "Newer" is not "more realistic" here |

No base is chosen today. The choice is forced by G1's outcome: if only a
stock-kernel contract ever becomes available, candidates A–C are the menu;
if mainline acceptance ever opens, candidate D re-enters evaluation.

## Userspace dependency map (what must exist, any candidate)

- **Init/service mgmt:** Android init (`init.rc`, ueventd, logd) + SELinux
  policy (stock enforcing; policies are per-build work, *Unknown* for custom).
- **Runtime/libs:** ART + Bionic (from the chosen AOSP branch); vendor
  `libqc-opt.so`-class extensions are stock extras, not requirements.
- **Graphics:** either KGSL path (stock gralloc/hwcomposer/copybit +
  `libkgsl` userspace, Adreno 320 blobs) *or* DRM path (mainline MSM +
  Freedreno GLES with Android gralloc/HWC — unproven integration).
- **Audio:** QDSP6 legacy stack (`audio.primary.mpq8064`, APR/SMD,
  `q6.*` firmware) on downstream; mainline has no equivalent machine
  driver today. HDMI/TOSLINK (DIT4192) sits behind this.
- **Wi-Fi:** ath6kl_usb driver + `wpa_supplicant` (stock config names
  `ath6kl` overlay) + firmware (`ath6k/AR6004/hw3.0/fw.ram.bin` + `bdata.bin_usb` in stock; hw1.3 entries are dangling symlinks),
  `bdata.bin`; per-unit `softmac.bin` from persist — provisioning story
  required).
- **Bluetooth:** AR3002 — stock WCNSS/SMD transport + `btremoted`;
  mainline transport unresolved for *both* projects (shared blocker).
- **Input:** BT HID remote (framework InputReader + keylayout) + HDMI-CEC
  HAL events; no touchscreen/keyboard on the box itself.
- **Storage:** GPT by-name partitions (names verified; sizes on current
  units Unknown); Android OTA/recovery model is a design input, gated by G1/G3.
- **Apps:** TV launcher + leanback apps must target the chosen API level;
  API ceiling is the main user-visible cost of candidates A/B.

## Licensing / redistribution constraints

- AOSP/LineageOS code: Apache-2.0 (LineageOS also GPL kernel patches) — redistributable.
- **Vendor blobs/firmware from stock** (KGSL userspace, HAL `.so`s, Q6/ath6k
  firmware, `wcd9310` bins): proprietary Amazon/Qualcomm/Atheros terms.
  Model after LineageOS: build locally against *user-extracted* stock
  files; the project distributes scripts/configs, never the blobs.
- Freedreno/Mesa (MIT) / mainline drivers (GPL-2.0): redistributable,
  relevant only to the mainline-kernel candidate.

## Known blockers & proposed development order

1. **G1/G2/G3** (gates doc) — everything waits on these.
2. Blob inventory + licence-sorted manifest from the stock image
   (which `.so`/fw files each HAL needs) — pure host work, next step.
3. Sibling device-tree archaeology: flo/yuga/mako downstream trees as
   porting references (peripherals differ; HAL *patterns* transfer).
4. AOSP 5.1-matching build bring-up on host (compile only), then step
   versions only with evidence each step boots *somewhere* (sibling) first.
5. TV-UX definition: launcher replacement strategy that removes the
   HomeStarter coupling explicitly.

## Sources

| Source | Publisher | Accessed | Tier |
| --- | --- | --- | --- |
| Stock package inventory ([firmware inventory](../research/firmware-5.2.7.4-inventory.md)) | Project analysis of Amazon artifact | 2026-12-28 | Primary (artifact) |
| LineageOS flo device wiki (kernel 3.4; supported 14.1) https://wiki.lineageos.org/devices/flo | LineageOS | 2026-12-28 | Secondary |
| LineageOS flox device wiki (17.1/18.1 previously supported; unmaintained) https://wiki.lineageos.org/devices/flox | LineageOS | 2026-12-28 | Secondary |
| AOSP boot-image-header documentation https://source.android.com/docs/core/architecture/bootloader/boot-image-header | Google AOSP | 2026-12-28 | Primary (platform) |
| Toolkit README (API-22 app ceilings, HomeStarter coupling) | Community project | 2026-12-28 | Secondary |
