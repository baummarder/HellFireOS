#!/usr/bin/env python3
"""Reconstruct a raw system image from a block-OTA transfer list (v2/v3).

Supports only `erase` and `new` commands (full-OTA case) and fails loudly
on anything else (stash/move/zero/if-range need a source image).
Block size is fixed at 4096 here; adjust BLOCK if your device differs.

Usage: scripts/apply_transfer.py <transfer.list> <new.dat> <out.raw.img>
"""
import sys
from pathlib import Path

BLOCK = 4096


def ranges(nums: list[int]) -> list[tuple[int, int]]:
    # Transfer-list ranges are [start, end) pairs. (Validated against the
    # bueller 5.2.7.4 list: exclusive-end sums match total_new and .dat size.)
    if len(nums) % 2:
        raise ValueError(f"odd range count: {nums}")
    return [(nums[i], nums[i + 1]) for i in range(0, len(nums), 2)]


def main() -> int:
    tl_path, dat_path, out_path = map(Path, sys.argv[1:4])
    lines = [l.strip() for l in tl_path.read_text().splitlines() if l.strip()]
    version = int(lines[0])
    if version < 2:
        raise SystemExit(f"transfer list v{version}: unsupported (erase/new only)")
    total_new = int(lines[1])
    # v2/v3: lines[2] = stash entries, lines[3] (v3) = max stash id; cmds follow.
    cmds = lines[4:] if version >= 3 else lines[3:]

    dat = dat_path.read_bytes()
    img = bytearray()
    src_blocks = 0
    for cmd in cmds:
        parts = cmd.split()
        op, args = parts[0], [int(x) for x in parts[1].split(",") if x != ""]
        if op == "erase":
            n, rr = args[0], args[1:]  # n = number of values that follow
            assert len(rr) == n, cmd
            top = max(e for _s, e in ranges(rr))
            if len(img) < top * BLOCK:
                img.extend(b"\0" * (top * BLOCK - len(img)))
        elif op == "new":
            n, rr = args[0], args[1:]  # n = number of values that follow
            assert len(rr) == n, cmd
            for s, e in ranges(rr):
                need = (e - s) * BLOCK
                chunk = dat[src_blocks * BLOCK:src_blocks * BLOCK + need]
                assert len(chunk) == need, f"short .dat at block {src_blocks}"
                if len(img) < e * BLOCK:
                    img.extend(b"\0" * (e * BLOCK - len(img)))
                img[s * BLOCK:e * BLOCK] = chunk
                src_blocks += e - s
        else:
            raise SystemExit(f"unsupported command (needs source image): {cmd[:80]}")
    assert src_blocks == total_new, f"new blocks {src_blocks} != header {total_new}"
    assert src_blocks * BLOCK == len(dat), f"dat size {len(dat)} != {src_blocks * BLOCK}"
    out_path.write_bytes(bytes(img))
    print(f"reconstructed {out_path}: {len(img)} bytes ({src_blocks} new blocks)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
