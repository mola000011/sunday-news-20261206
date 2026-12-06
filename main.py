#!/usr/bin/env python3
"""Entrypoint: copy the pre-rendered entry.png to MAKEFUN_OUTPUT_DIR.

Stdlib only. No Pillow, no network, no rendering here: the image is
rendered by generate_image.py at build time and ships with the repo.
"""

import os
import struct


def png_size(path):
    with open(path, "rb") as handle:
        header = handle.read(33)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    width, height = png_size(src)
    if width > 1024 or height > 1024:
        raise SystemExit(f"entry.png is {width}x{height}, over the 1024x1024 cap")
    if os.path.getsize(src) > 1024 * 1024:
        raise SystemExit("entry.png is over the 1 MiB cap")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as fin, open(dst, "wb") as fout:
        fout.write(fin.read())
    print(f"wrote {dst} ({width}x{height})")


if __name__ == "__main__":
    main()
