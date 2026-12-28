# Third-Party Projects & Tools — Research Index

External projects relevant to HellFireOS research on `bueller`, with their licenses.
**Status** uses three precise meanings:

- **Used** — code from the project ships in HellFireOS (none today).
- **Investigated** — read and evaluated as a research reference.
- **Considered** — identified as a possible future dependency; not adopted.

HellFireOS itself is Apache-2.0 (see [LICENSE](../../LICENSE)). No project below is
integrated into HellFireOS; claiming otherwise would be inaccurate at this stage.

| Project | Upstream | License | Purpose | Relation to HellFireOS | Status |
| --- | --- | --- | --- | --- | --- |
| Fire TV Bueller Toolkit | <https://github.com/Delitants/firetv-bueller-toolkit> | MIT for the toolkit's original scripts and payload (**Verified** in its README) | Host-side temporary-root, debloat, launcher, and rollback workflow for Fire OS 5.2.7.4 | Primary research reference for stock-system behaviour and limits | Investigated |
| Dirty COW helper (CVE-2016-5195) | <https://github.com/timwr/CVE-2016-5195> | **No license file found** for the timwr repository in this pass. The official Dirty COW project site states that its code, images and documentation are in the public domain (CC0). | Page-cache overlay used to obtain temporary root on the tested build | Mechanism studied to understand temporary-root limits; not shipped | Investigated |
| Projectivy Launcher | <https://github.com/spocky/miproja1/releases> | Check upstream (premium APK is not redistributed by the toolkit) | Alternative TV launcher for Android 5.1/API 22 devices (4.36 is the last API-22-compatible release, per toolkit) | Research into launcher replacement on stock Fire OS; not part of HellFireOS | Considered |
| Aurora Store (OSS) | <https://github.com/whyorean/AuroraStore> | GPL-3.0 (verified license file) | Optional FOSS app store client; 4.7.5 is the last Android 5.0/5.1 release, per toolkit | Optional stock-environment tool only; not part of HellFireOS | Considered |
| Android platform tools (adb) | <https://developer.android.com/tools/adb> | Check upstream (Android SDK license) | Host-side device communication used by all documented workflows | Standard research tooling; not shipped | Considered |
| postmarketOS `amazon-bueller` notes | <https://wiki.postmarketos.org/wiki/Amazon_Fire_TV_%28amazon-bueller%29> | Wiki license not verified in this pass. The postmarketOS packaging repository (pmaports) is **GPL-3.0** (verified LICENSE file). Project renamed **Nura** in 2026; old `gitlab.postmarketos.org` URLs redirect to `gitlab.nura.eco` (audit-verified). | Community Linux-port notes for this hardware; "Booting: No" on the device category page (earlier pass; wiki bot-blocked in 2026-12-28 audit). Downstream APQ8064 fork kernel removed Nov 2025 in favour of mainline kernels (project blog) | Research lead for kernel/driver questions; compatibility unverified | Investigated |
| postmarketOS tooling (pmbootstrap, pmaports) | <https://gitlab.postmarketos.org/postmarketOS/pmaports> | **GPL-3.0** (verified LICENSE file; pmbootstrap is also GPLv3 per its README) | Build and packaging tooling for postmarketOS | Reference only; not used | Considered |
| Historical unlock work | <https://github.com/rhcp011235/firetv_bootloader_unlock> | **No license file found** in this research pass (repository is public and described as open source; license unverified) | Early bootloader-unlock research for old generations | Historical context for boot-process research; not applicable to current units per reports; not used | Investigated |
| Freedreno (Mesa Gallium3D driver, MSM DRM kernel driver, xf86-video-freedreno) | <https://docs.mesa3d.org/drivers/freedreno.html> | **MIT** for the Mesa core and generally for the drivers (**Verified**, Mesa license documentation); individual files may carry their own licenses. The MSM DRM kernel driver is GPL-2.0 (kernel). | Open reverse-engineered graphics stack for Adreno A2xx/A3xx GPUs, including the A3xx generation used by Adreno 320 | Research reference for GPU and display-driver questions (hardware notes, stage 4); not shipped | Investigated |

## Notes

- Licenses marked "check upstream" were not verified from a license file during this
  research pass; verify before any future integration.
- The toolkit pins upstream artifacts by hash (Dirty COW source commit, Projectivy 4.36
  SHA-256, Aurora APK hash + signing fingerprint) — good practice to copy for any future
  HellFireOS tooling.
- Amazon's own apps/firmware are proprietary and never redistributed by HellFireOS.
- The toolkit README also notes that its Amazon Fire TV Remote APK (1.0.17.00) is proprietary Amazon
  software and not covered by the toolkit's MIT license. HellFireOS does not redistribute it.
