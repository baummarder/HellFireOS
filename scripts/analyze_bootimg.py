#!/usr/bin/env python3
"""Parse an Android boot.img and summarise kernel/DTB/ramdisk facts.

Reports header fields (kernel/ramdisk/second sizes, page size, cmdline),
the kernel "Linux version" banner, embedded IKCONFIG highlights, FDT
(dtb) magic locations, and the ramdisk cpio file list. Metadata only:
suitable for publishing research findings about a stock boot image.

Usage: scripts/analyze_bootimg.py <boot.img> [--dump-config PATH]
"""
import gzip
import re
import struct
import sys
from pathlib import Path


def u32(data: bytes, off: int) -> int:
    return struct.unpack_from("<I", data, off)[0]


def align(x: int, page: int) -> int:
    return (x + page - 1) // page * page


def decode_os_version(v: int) -> str:
    a, b, c, rest = (v >> 25) & 0x7F, (v >> 18) & 0x7F, (v >> 11) & 0x7F, v & 0x7FF
    # rest: year<<4 | month (for v1+ encoding); best effort display only.
    return f"a={a} b={b} c={c} rest=0x{rest:03x} (raw 0x{v:08x})"


def main() -> int:
    img = Path(sys.argv[1]).read_bytes()
    if img[:8] != b"ANDROID!":
        print("not an Android boot image (bad magic)")
        return 1
    kernel_size, kernel_addr = u32(img, 8), u32(img, 12)
    ramdisk_size, ramdisk_addr = u32(img, 16), u32(img, 20)
    second_size, second_addr = u32(img, 24), u32(img, 28)
    tags_addr, page = u32(img, 32), u32(img, 36)
    word40, word44 = u32(img, 40), u32(img, 44)
    # v0 images have no header_version: word40 is os_version.
    if word40 in (0, 1, 2, 3, 4) and word44 != 0:
        hdr_ver, os_ver = word40, word44
    else:
        hdr_ver, os_ver = 0, word40
    name = img[48:64].split(b"\0")[0].decode("utf-8", "replace")
    cmdline = img[64:576].split(b"\0")[0].decode("utf-8", "replace")
    print(f"page_size={page} header_version={hdr_ver}")
    print(f"kernel_size={kernel_size} kernel_addr=0x{kernel_addr:08x}")
    print(f"ramdisk_size={ramdisk_size} ramdisk_addr=0x{ramdisk_addr:08x}")
    print(f"second_size={second_size} second_addr=0x{second_addr:08x} tags_addr=0x{tags_addr:08x}")
    print(f"os_version: {decode_os_version(os_ver)}")
    print(f"name={name!r}")
    print(f"cmdline={cmdline!r}")

    k_off = page
    r_off = k_off + align(kernel_size, page)
    kernel_raw = img[k_off:k_off + kernel_size]

    # zImage payload is usually gzip-compressed; decompress when possible
    # (trailing bytes after the gzip stream, e.g. an appended DTB, are kept).
    kernel = kernel_raw
    gz = kernel_raw.find(b"\x1f\x8b\x08")
    if gz >= 0:
        import zlib

        d = zlib.decompressobj(31)
        try:
            kernel = d.decompress(kernel_raw[gz:])
            trailing = kernel_raw[gz + (len(kernel_raw[gz:]) - len(d.unused_data)):]
            print(f"kernel: gzip at +{gz}, decompressed {len(kernel)} bytes, "
                  f"trailing-after-stream {len(trailing)} bytes")
        except Exception as e:
            print(f"kernel gzip decompress failed: {e}")

    m = re.search(rb"Linux version [ -~]{10,200}", kernel)
    print(f"kernel banner: {m.group(0).decode() if m else 'NOT FOUND'}")

    ik = kernel.find(b"IKCFG_ST")
    if ik >= 0:
        # IKCFG_ST followed by gzip stream, terminated by IKCFG_ED.
        start = ik + 8
        blob = kernel[start:]
        # gzip header is right after the magic in this layout
        try:
            cfg = gzip.decompress(blob[: blob.find(b"IKCFG_ED") if b"IKCFG_ED" in blob else len(blob.rstrip(b"\0"))]).decode("utf-8", "replace")
        except Exception as e:  # fall back: scan raw
            cfg = ""
            print(f"IKCONFIG decompress failed: {e}")
        if cfg:
            if len(sys.argv) > 3 and sys.argv[2] == "--dump-config":
                Path(sys.argv[3]).write_text(cfg)
                print(f"IKCONFIG dumped to {sys.argv[3]} ({len(cfg.splitlines())} lines)")
            keys = ["CONFIG_ARM=", "CONFIG_LOCALVERSION", "CONFIG_CMDLINE",
                    "CONFIG_MSM", "CONFIG_DRM_MSM", "CONFIG_ARCH_MSM", "CONFIG_PREEMPT"]
            print("IKCONFIG present, highlights:")
            for line in cfg.splitlines():
                if any(line.startswith(k) for k in keys):
                    print(f"  {line}")
    else:
        print("IKCONFIG: NOT FOUND")

    dtb_magic = bytes.fromhex("d00dfeed")
    hits = [m.start() for m in re.finditer(re.escape(dtb_magic), img)]
    print(f"FDT magic hits (boot.img offsets): {hits[:10]}{' ...' if len(hits) > 10 else ''}")
    for off in hits[:3]:
        if off + 8 <= len(img):
            total = struct.unpack_from(">I", img, off + 4)[0]
            print(f"  dtb at {off}: totalsize={total}")
    khits = [m.start() for m in re.finditer(re.escape(dtb_magic), kernel)]
    print(f"FDT magic hits (decompressed kernel offsets): {khits[:10]}")

    ramdisk = img[r_off:r_off + ramdisk_size]
    if ramdisk[:2] == b"\x1f\x8b":
        raw = gzip.decompress(ramdisk)
        print(f"ramdisk: gzip cpio, decompressed {len(raw)} bytes, entries:")
        pos = 0
        while pos + 110 <= len(raw) and raw[pos:pos + 6] == b"070701":
            hdr = raw[pos:pos + 110]
            namesize = int(hdr[94:102], 16)
            filesize = int(hdr[54:62], 16)
            name_raw = raw[pos + 110:pos + 110 + namesize].rstrip(b"\0")
            print(f"  {name_raw.decode('utf-8', 'replace')} ({filesize} bytes)")
            pos += 110 + namesize
            pos = (pos + 3) & ~3
            pos += (filesize + 3) & ~3
            if name_raw == b"TRAILER!!!":
                break
    else:
        print(f"ramdisk: not gzip (first bytes {ramdisk[:4].hex()})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
