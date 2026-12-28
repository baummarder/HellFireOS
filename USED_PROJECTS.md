# Used Projects

This document lists third-party projects and components relevant to HellFireOS, with their
purpose, license, and honest status: **Used** (ships in HellFireOS), **Investigated**
(evaluated as research reference), or **Considered** (possible future dependency).

> HellFireOS is at research stage: no external project is integrated into a HellFireOS
> codebase yet, because no codebase exists. Entries below are therefore *Investigated* or
> *Considered* — never presented as integrated.

## Projects

### Fire TV Bueller Toolkit — Investigated

- **Upstream:** <https://github.com/Delitants/firetv-bueller-toolkit>
- **License:** MIT for the toolkit's original scripts/payload (per its README); downloaded
  components keep their own licenses.
- **Purpose:** Host-side temporary-root (CVE-2016-5195), debloat, Projectivy/Aurora, and
  rollback workflow for Fire OS 5.2.7.4 on `bueller`, with carefully documented boundaries.
- **Relation to HellFireOS:** Primary research reference for stock Fire OS behaviour,
  temporary-root limits, and the tested-build identity. Summarized in original form in
  [docs/research/firmware.md](docs/research/firmware.md) and
  [docs/guides/stock-fire-os.md](docs/guides/stock-fire-os.md).

### Projectivy Launcher — Considered

- **Upstream:** <https://github.com/spocky/miproja1/releases>
- **License:** Check upstream (the premium APK is not redistributed by third parties).
- **Purpose:** Alternative TV launcher; release 4.36 is reported as the last version
  supporting Android 5.1/API 22.
- **Relation:** Researched as part of stock-Fire-OS launcher replacement; not a HellFireOS
  component.

### Aurora Store (OSS) — Considered

- **Upstream:** <https://github.com/whyorean/AuroraStore>
- **License:** GPL-3.0 (verified license file).
- **Purpose:** Optional open-source app-store client for stock Fire OS (4.7.5 is the last
  Android 5.0/5.1 release, per the toolkit).
- **Relation:** Optional stock-environment tool only; not part of HellFireOS.

### Dirty COW helper (CVE-2016-5195) — Investigated

- **Upstream:** <https://github.com/timwr/CVE-2016-5195>
- **License:** No license file found in the timwr repository in this pass; the
  official Dirty COW project site states its code, images and documentation are
  public domain (CC0) — see [third-party tools](docs/tools/third-party-tools.md).
- **Purpose:** Page-cache overlay mechanism behind temporary root on the tested build.
- **Relation:** Mechanism studied to understand temporary-root limits; not shipped.

### postmarketOS `bueller` notes — Investigated

- **Upstream:** <https://wiki.postmarketos.org/wiki/Amazon_Fire_TV_%28amazon-bueller%29>
- **License:** Wiki license not verified in this pass; the pmaports packaging
  repository is GPL-3.0 (verified LICENSE file; project renamed Nura in 2026,
  old URLs redirect) — see [third-party tools](docs/tools/third-party-tools.md).
- **Purpose:** Community Linux-port notes for this hardware.
- **Relation:** Research lead for kernel/driver questions; compatibility unverified.

As development progresses, any external projects, libraries, tools, or components actually
used by the project will be added here with their purpose, license, and exact status.
