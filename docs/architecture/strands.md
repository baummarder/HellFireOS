# HellFireOS Strands — Android (primary) and HellFireCFW (reference)

This document records the two strands the project may pursue. Only **HellFireOS** (Android-based) is
the active strand. **HellFireCFW** (mainline Linux) is kept as a reference strand so that shared
research is not lost. Neither strand is ready for users. Both depend on the open questions in
[boot process research](../research/boot-process.md).

Evidence labels follow the [README](../../README.md).

## Shared gate (applies to both strands)

No implementation work on either strand starts until the boot path is documented from primary sources:

1. Partition layout and which partitions can be read or written under stock policy.
2. Acceptance rules for boot images on the stock boot chain.
3. Scope and state of the eFuse downgrade barrier reported from 51.1.4.1 onward.

The project does not research ways to bypass that barrier. The barrier is a security control on the
hardware, and bypassing it is outside what this repository documents. Work that depends on an open boot
path will be recorded as blocked until a sanctioned route is documented, for example an official
vendor process or a device whose bootloader policy allows custom images.

## HellFireOS — Android-based strand (active)

- **Basis:** Fire OS 5 is a fork of Android 5.1 (API 22). AOSP 5.1.1 (`5.1.1_r38`) is publicly
  available. *Verified* — Wikipedia (Android Lollipop); Amazon Developer, Fire OS overview.
- **Reference devices:** Google Nexus 4 (`mako`) uses APQ8064, the same SoC family as the Fire TV. *Verified*
  — LineageOS wiki. The Nexus 7 (2013) is **MSM8960T**, not APQ8064, per LineageOS; earlier wording in
  this repository said otherwise and is corrected. See the [testbed research](testbed.md).
- **Main gaps:** a device tree and vendor layer for this board, the Fire OS 5 kernel source (not found
  in this research pass), and vendor blobs that cannot be redistributed by this project.
- **Next research items:** locate the Fire OS 5 kernel source publication, if any; map the Fire OS 5
  userspace differences against AOSP 5.1.1; list which blobs a user would have to extract from their own
  device.
- **Status:** *Planned*, blocked by the shared gate.

## HellFireCFW — mainline Linux strand (reference)

- **Basis:** APQ8064 is listed as mainline by the postmarketOS wiki. *Verified*.
- **Upstream progress:** an initial Nexus 4 device tree (March 2025) reports working regulators, eMMC and
  volume keys. *Reported* — LKML/patchwork threads.
- **Change to note:** postmarketOS removed its APQ8064-specific kernel in November 2025. *Verified*. This
  strand would depend entirely on upstream support.
- **Main gaps:** no upstream device tree for `bueller`; display, GPU and remote input not validated.
- **Status:** *Planned* (reference only), blocked by the shared gate.

## Decision points

- Priority stays with HellFireOS until the shared gate is answered.
- HellFireCFW is revisited when either the Nexus 4 device-tree work produces reusable APQ8064 findings, or
  when upstream support for the Fire TV board appears.
- The Nexus 4 is the proposed testbed for shared APQ8064 work. See [testbed research](testbed.md).

## Sources

- Wikipedia, *Android Lollipop*: <https://en.wikipedia.org/wiki/Android_Lollipop>
- Amazon Developer, Fire OS overview: <https://developer.amazon.com/docs/fire-tv/fire-os-overview.html>
- LineageOS wiki, Google Nexus 4 (`mako`): <https://wiki.lineageos.org/devices/mako/>
- LineageOS wiki, Google Nexus 7 (2013, `flo`): <https://wiki.lineageos.org/devices/flo>
- postmarketOS wiki, Qualcomm Snapdragon 600 (APQ8064): <https://wiki.postmarketos.org/wiki/Qualcomm_Snapdragon_600_(APQ8064)>
- postmarketOS, APQ8064 kernel removal (Nov 2025): <https://postmarketos.org/edge/2025/11/17/apq8064-kernel-removed/>
- LKML/patchwork, Nexus 4 initial device tree (v5, March 2025): <https://patchew.org/linux/20250316-lg-nexus4-mako-v5-1-79feae815a85@ixit.cz>
