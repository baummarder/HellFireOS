#!/usr/bin/env python3
"""Inventory a signed Android OTA update package (metadata only).

Prints package hashes, entry table with per-file SHA-256, selected
metadata files (ota.prop, transfer list, build props), and the signing
certificate subject/issuer via openssl. Intended for research inventories:
publish the output, never the firmware itself.

Usage: scripts/inventory_update.py <update.zip> [--extract small-files-dir]
"""
import hashlib
import subprocess
import sys
import zipfile
from pathlib import Path

TEXT_FILES = [
    "ota.prop",
    "META-INF/com/android/metadata",
    "system.transfer.list",
    "META-INF/com/amazon/android/target.system.devicepath",
    "META-INF/com/amazon/android/target.system.map",
]


def sha256_stream(f) -> str:
    h = hashlib.sha256()
    while chunk := f.read(1 << 20):
        h.update(chunk)
    return h.hexdigest()


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    pkg = Path(sys.argv[1])
    extract_dir = Path(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[2] == "--extract" else None

    data = pkg.read_bytes()
    print(f"package: {pkg.name} size={len(data)}")
    print(f"md5:    {hashlib.md5(data).hexdigest()}")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")

    with zipfile.ZipFile(pkg) as z:
        print(f"\nentries: {len(z.infolist())}")
        for info in z.infolist():
            with z.open(info) as f:
                digest = sha256_stream(f) if info.file_size else hashlib.sha256(b"").hexdigest()
            print(f"{info.file_size:>12}  {digest}  {info.filename}")
            if extract_dir and info.file_size <= 16 * 1024 * 1024:
                out = extract_dir / info.filename
                out.parent.mkdir(parents=True, exist_ok=True)
                out.write_bytes(z.read(info.filename))

        for name in TEXT_FILES:
            if name in z.namelist():
                print(f"\n--- {name} ---")
                print(z.read(name).decode("utf-8", "replace").rstrip())

        for name in ("system/build.prop", "META-INF/com/amazon/android/target.build.prop"):
            if name in z.namelist():
                print(f"\n--- {name} (ro.* keys) ---")
                for line in z.read(name).decode("utf-8", "replace").splitlines():
                    if line.startswith("ro.") and "=" in line:
                        print(line)

        if "META-INF/CERT.RSA" in z.namelist():
            cert = z.read("META-INF/CERT.RSA")
            print("\n--- signing certificate (openssl pkcs7) ---")
            p = subprocess.run(
                ["openssl", "pkcs7", "-inform", "DER", "-print_certs", "-text", "-noout"],
                input=cert, capture_output=True,
            )
            text = p.stdout.decode("utf-8", "replace") + p.stderr.decode("utf-8", "replace")
            for line in text.splitlines():
                s = line.strip()
                if s.startswith(("Subject:", "Issuer:", "Not Before", "Not After", "Serial Number")):
                    print(s)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
