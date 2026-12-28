#!/usr/bin/env python3
"""Convert an Android sparse image to a raw image (stdlib only).

Usage: scripts/sparse2raw.py <sparse.img> <raw.img>
Handles RAW/FILL/DONT_CARE/CRC32 chunks of the standard sparse format.
"""
import struct
import sys
from pathlib import Path

CHUNK_RAW, CHUNK_FILL, CHUNK_DONT_CARE, CHUNK_CRC = 0xCAC1, 0xCAC2, 0xCAC3, 0xCAC4


def main() -> int:
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    data = src.read_bytes()
    magic, major, _minor, fhsz, chsz, blksz, total_blks, total_chunks, _cksum = struct.unpack_from(
        "<IHHHHIIII", data, 0
    )
    if magic != 0xED26FF3A:
        print(f"bad sparse magic 0x{magic:08x}")
        return 1
    print(f"sparse v{major} blk_sz={blksz} total_blocks={total_blks} chunks={total_chunks}")
    out = bytearray(total_blks * blksz)
    off = fhsz
    pos = 0
    for _ in range(total_chunks):
        ctype, _res, blocks, hdr_sz = struct.unpack_from("<HHII", data, off)
        payload = off + hdr_sz
        span = blocks * blksz
        if ctype == CHUNK_RAW:
            out[pos:pos + span] = data[payload:payload + span]
            off = payload + span
        elif ctype == CHUNK_FILL:
            (val,) = struct.unpack_from("<I", data, payload)
            out[pos:pos + span] = struct.pack("<I", val) * (span // 4)
            off = payload + 4
        elif ctype == CHUNK_DONT_CARE:
            off = payload
        elif ctype == CHUNK_CRC:
            break
        else:
            print(f"unknown chunk type 0x{ctype:04x}")
            return 1
        pos += span
    dst.write_bytes(bytes(out))
    print(f"wrote {dst} ({len(out)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
