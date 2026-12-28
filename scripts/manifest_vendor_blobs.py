#!/usr/bin/env python3
"""Build a vendor-blob manifest from an extracted stock system image tree.

Walks the extracted /lib, /etc/firmware, /etc/wifi, /bin trees and emits
CSV + JSON rows for components that look vendor/proprietary (HALs,
firmware, kernel modules, vendor daemons, configs). Metadata only:
ELF class/machine are parsed from headers; license fields default to
"unknown" unless a LICENSE/NOTICE file sits beside the component --
filenames alone never prove a license.

Usage:
  manifest_vendor_blobs.py --root <extracted-tree> --out-csv F.csv --out-json F.json
The extracted tree is expected to contain lib/, etc/, bin/ subdirs
(as produced by extracting the reconstructed system image).
"""
import argparse
import csv
import hashlib
import json
import os
import re
import struct
from pathlib import Path

VENDOR_SO_RE = re.compile(
    r"msm8960|mpq8064|apq8064|qcom|qc_|kgsl|adreno|mm-|omx|vidc|wcd|"
    r"loc_|gps|time_|drm|widevine|playready|hdcp|qsee|secure|sensor|"
    r"audio|bt_|bluetooth|wifi|ath6|wcnss", re.I)
DAEMON_RE = re.compile(
    r"thermald|thermal|qseecomd|btremoted|mpdecision|qrngd|time_daemon|"
    r"qcks|ath6kl|wcnss|netmgr|rmt_|subsys|charge|healthd|mm-qcamera|"
    r"sensors|gps|location|fm_|iris|factory_provision|set_eth|dnsmasq|"
    r"wpa_|hostapd|ril|radio|modem|kickstart", re.I)
SUBSYSTEMS = [
    (r"lib/hw/gralloc|lib/hw/hwcomposer|lib/hw/copybit|egl|kgsl|adreno", "graphics"),
    (r"audio|mpq8064|qdsp|wcd", "audio"),
    (r"ath6k|wcnss|wifi|wlan", "wifi"),
    (r"ar3k|bluetooth|bt_|btremote", "bluetooth"),
    (r"camera|qcamera", "camera"),
    (r"vidc|omx|codec|stagefright", "media-codec"),
    (r"sensor", "sensors"),
    (r"hdcp|drm|widevine|playready", "drm-content-protection"),
    (r"thermal", "thermal"),
    (r"qsee|secure|keystore|keymaster", "secure-world"),
    (r"hEmoji|gps|loc_", "location"),
]

ELF_MACHINE = {3: "x86", 40: "ARM", 183: "AArch64", 62: "x86-64", 8: "MIPS"}


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        while chunk := f.read(1 << 20):
            h.update(chunk)
    return h.hexdigest()


def elf_info(data: bytes) -> tuple[str, str]:
    if len(data) < 20 or data[:4] != b"\x7fELF":
        return "", ""
    ei_class = {1: "ELF32", 2: "ELF64"}.get(data[4], "?")
    endian = "<" if data[5] == 1 else ">"
    try:
        machine = struct.unpack_from(endian + "H", data, 18)[0]
    except struct.error:
        machine = 0
    return ei_class, ELF_MACHINE.get(machine, f"machine{machine}")


def version_hint(p: Path) -> str:
    try:
        data = p.read_bytes()[:2_000_000]
    except OSError:
        return ""
    for pat in (rb"Qualcomm[^\x00\n]{0,60}", rb"[Vv]ersion[: ]\s*([0-9][^\x00\n]{0,30})",
                rb"ACDB[^\x00\n]{0,30}", rb"AR[0-9]{4}[^\x00\n]{0,20}"):
        m = re.search(pat, data)
        if m:
            return m.group(0).decode("utf-8", "replace").strip()
    return ""


def subsystem(path: str) -> str:
    low = path.lower()
    for pat, name in SUBSYSTEMS:
        if re.search(pat, low):
            return name
    if "/modules/" in low:
        return "kernel-module"
    if "firmware" in low:
        return "firmware"
    if "/hw/" in low:
        return "hal"
    return "unknown-vendor"


def needed_by(sub: str, path: str) -> str:
    if sub in ("graphics", "audio", "sensors", "drm-content-protection", "camera"):
        return "HellFireOS(downstream-path);CFW-unknown"
    if sub in ("wifi", "bluetooth", "firmware", "kernel-module"):
        return "both"
    return "unknown"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--modem-dir", default=None,
                    help="dir containing modem-partition image/ files (optional)")
    ap.add_argument("--out-csv", required=True)
    ap.add_argument("--out-json", required=True)
    args = ap.parse_args()
    root = Path(args.root)
    rows = []

    candidates: list[tuple[Path, str]] = []  # (local path, in-image path)

    def add_tree(rel_dir: str, prefix: str):
        base = root / rel_dir
        if not base.exists():
            return
        for f in sorted(base.rglob("*")):
            if f.is_file() and not f.is_symlink():
                candidates.append((f, f"/system/{prefix}/{f.relative_to(base)}"))

    hw = root / "lib" / "hw"
    if hw.exists():
        for f in sorted(hw.iterdir()):
            if f.is_file() and not f.is_symlink():
                candidates.append((f, f"/system/lib/hw/{f.name}"))
    fw = root / "etc" / "firmware"
    if fw.exists():
        # Include symlinks: stock firmware trees use them heavily
        # (-> /firmware/image/*, -> ..._usb variants, -> persist softmac).
        for f in sorted(p for p in fw.rglob("*") if p.is_file() or p.is_symlink()):
            candidates.append((f, f"/system/etc/firmware/{f.relative_to(fw)}"))
    if args.modem_dir:
        md = Path(args.modem_dir)
        img = md / "image"
        if img.exists():
            for f in sorted(p for p in img.iterdir() if p.is_file()):
                candidates.append((f, f"/firmware/image/{f.name}"))
    lib = root / "lib"
    if lib.exists():
        for f in sorted(p for p in lib.rglob("*.so") if p.is_file()):
            if VENDOR_SO_RE.search(f.name):
                candidates.append((f, f"/system/lib/{f.relative_to(lib)}"))
    vend = root / "vendor"
    if vend.exists():
        # Everything under vendor/ is vendor-supplied by definition.
        for f in sorted(p for p in vend.rglob("*") if p.is_file()):
            candidates.append((f, f"/system/vendor/{f.relative_to(vend)}"))
    mods = root / "lib" / "modules"
    if mods.exists():
        for f in sorted(p for p in mods.rglob("*.ko") if p.is_file()):
            candidates.append((f, f"/system/lib/modules/{f.relative_to(mods)}"))
    bindir = root / "bin"
    if bindir.exists():
        for f in sorted(bindir.iterdir()):
            if f.is_file() and not f.is_symlink() and DAEMON_RE.search(f.name):
                candidates.append((f, f"/system/bin/{f.name}"))
    for name in ("etc/wifi/*", "etc/DxHDCP.cfg", "etc/audio*.conf", "etc/*.prop"):
        for f in sorted(root.glob(name)):
            if f.is_file():
                candidates.append((f, f"/system/{f.relative_to(root)}"))

    seen = set()
    for local, in_image in candidates:
        if in_image in seen:
            continue
        seen.add(in_image)
        if local.is_symlink():
            raw_target = os.readlink(local)
            cleaned = raw_target
            for prefix in ("/tmp/opencode/hellfireos/blobextract3", str(root)):
                if cleaned.startswith(prefix + "/"):
                    cleaned = cleaned[len(prefix):]
                    break
            sub = subsystem(in_image)
            rows.append({
                "path_in_firmware": in_image,
                "local_extracted_path": str(local),
                "filename": local.name,
                "size_bytes": len(cleaned),
                "sha256": hashlib.sha256(cleaned.encode()).hexdigest(),
                "file_type": "symlink",
                "elf_class": "",
                "elf_machine": "",
                "subsystem": sub,
                "version_hint": f"-> {cleaned}",
                "device_specific": bool(re.search(r"bueller|msm8960|mpq8064|apq8064|qcom", in_image, re.I)),
                "needed_by": needed_by(sub, in_image),
                "license_status": "unknown",
                "redistribution": "unknown — treat as proprietary; do not redistribute",
                "confidence": "high" if "/firmware/" in in_image else "medium (name heuristic)",
            })
            continue
        data_head = local.read_bytes()[:64]
        elf_class, machine = elf_info(data_head)
        is_elf = data_head[:4] == b"\x7fELF"
        ftype = ("ELF shared object" if ".so" in local.name else
                 "ELF executable" if is_elf else
                 "kernel module" if local.suffix == ".ko" else
                 "firmware/config data")
        sub = subsystem(in_image)
        sibling_license = any((local.parent / n).exists()
                                for n in ("LICENSE", "LICENSE.txt", "NOTICE", "COPYING"))
        rows.append({
            "path_in_firmware": in_image,
            "local_extracted_path": str(local),
            "filename": local.name,
            "size_bytes": local.stat().st_size,
            "sha256": sha256(local),
            "file_type": ftype,
            "elf_class": elf_class,
            "elf_machine": machine,
            "subsystem": sub,
            "version_hint": version_hint(local) if is_elf else "",
            "device_specific": bool(re.search(r"bueller|msm8960|mpq8064|apq8064|qcom", in_image, re.I)),
            "needed_by": needed_by(sub, in_image),
            "license_status": "license_file_found" if sibling_license else "unknown",
            "redistribution": "unknown — treat as proprietary; do not redistribute",
            "confidence": "high" if sub not in ("unknown-vendor",) else "medium (name heuristic)",
        })

    fieldnames = list(rows[0].keys()) if rows else []
    with open(args.out_csv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)
    Path(args.out_json).write_text(json.dumps(
        {"source_image": "system-51.6.5.6_user_656639420.raw.img",
         "extracted_root": str(root), "component_count": len(rows), "components": rows},
        indent=2) + "\n")
    print(f"components: {len(rows)}")
    from collections import Counter
    print("by subsystem:", dict(Counter(r["subsystem"] for r in rows)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
