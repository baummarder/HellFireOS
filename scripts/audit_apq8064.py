#!/usr/bin/env python3
"""Audit mainline APQ8064 support at a pinned kernel tag (read-only).

Fetches: the SoC DTSI node/compatible inventory, the APQ8064 board-DTS
file list, the Adreno gpulist firmware mapping for revn=320, and
linux-firmware presence for A3xx files. Prints a Markdown fragment.

Usage: scripts/audit_apq8064.py [vTag]   (default v6.6)
"""
import re
import sys
import urllib.request

TAG = sys.argv[1] if len(sys.argv) > 1 else "v6.6"
RAW = f"https://raw.githubusercontent.com/torvalds/linux/{TAG}"
UA = {"User-Agent": "HellFireOS-audit/1.0"}


def fetch(url: str) -> str:
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def head(url: str) -> int:
    try:
        with urllib.request.urlopen(urllib.request.Request(url, method="HEAD", headers=UA), timeout=20) as r:
            return r.status
    except Exception as e:  # HTTPError carries .code
        return getattr(e, "code", -1)


def main() -> int:
    print(f"# APQ8064 mainline audit — kernel {TAG}\n")

    tree = fetch(
        f"https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/"
        f"arch/arm/boot/dts/qcom?h={TAG}"
    )
    boards = sorted(set(re.findall(r"qcom-apq8064-[a-z0-9-]+\.dts(?![a-z])", tree)))
    print("## Board DTS files for APQ8064")
    for b in boards:
        print(f"- `{b}`")
    print(f"- bueller board DTS present: {'yes' if any('bueller' in b for b in boards) else '**no**'}\n")

    dtsi = fetch(f"{RAW}/arch/arm/boot/dts/qcom/qcom-apq8064.dtsi")
    print("## DTSI nodes of interest (name: compatible)")
    pats = {
        "gpu": r"gpu:\s*adreno-3xx@\S+\s*\{\s*compatible = \"([^\"]+)\"",
        "hdmi": r"hdmi:\s*hdmi-tx@\S+\s*\{\s*compatible = \"([^\"]+)\"",
        "dsi0": r"dsi@4700000\s*\{\s*compatible = \"([^\"]+)\"",
        "dsi1": r"dsi@5800000\s*\{\s*compatible = \"([^\"]+)\"",
        "usb": r"usb\d:\s*usb@\S+\s*\{\s*compatible = \"([^\"]+)\"",
        "mmc": r"sdcc\d:\s*mmc@\S+\s*\{\s*compatible = \"([^\"]+)\"",
    }
    for label, pat in pats.items():
        m = re.search(pat, dtsi)
        print(f"- {label}: `{m.group(1)}`" if m else f"- {label}: (node not matched)")
    print(f"- nodes status=disabled: {dtsi.count('status = \"disabled\"')}, "
          f"status=okay: {dtsi.count('status = \"okay\"')}")
    print(f"- ethernet node present: {'yes' if 'ethernet' in dtsi else '**no**'}\n")

    dev = fetch(f"{RAW}/drivers/gpu/drm/msm/adreno/adreno_device.c")
    m = re.search(r"\.revn\s*=\s*320,.*?\[ADRENO_FW_PM4\]\s*=\s*\"([^\"]+)\",\s*"
                  r"\[ADRENO_FW_PFP\]\s*=\s*\"([^\"]+)\"", dev, re.S)
    print("## Adreno 320 (revn=320) firmware mapping (gpulist)")
    print(f"- PM4: `{m.group(1)}`  PFP: `{m.group(2)}`" if m else "- entry not found")
    gpu = fetch(f"{RAW}/drivers/gpu/drm/msm/adreno/adreno_gpu.c")
    a320 = "adreno_is_a320" in gpu
    print(f"- driver has A320 special-casing (adreno_is_a320): {a320}\n")

    print("## linux-firmware presence (kernel.org, HEAD)")
    for f in ("qcom/a300_pfp.fw", "qcom/a300_pm4.fw", "qcom/a320_pfp.fw", "qcom/a330_pfp.fw"):
        code = head(f"https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/plain/{f}")
        print(f"- {f}: HTTP {code}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
