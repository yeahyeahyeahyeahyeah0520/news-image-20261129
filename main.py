#!/usr/bin/env python3
"""Sum up 29 November 2026's world news in one image.

The image (entry.png, 1024x1024) is built at build time by tools/render.py
from 32 verified stories, all of which happened or were first reported on
Sunday 29 November 2026. This program only copies that image to the
output directory, using the Python standard library only, with no
network access and no randomness, so two runs write identical bytes.
"""
import os
import shutil
import struct
import sys


MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def check_image(path):
    """Print a warning on stderr if entry.png breaks the gate limits."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        print(f"picture cap: entry.png is {size} bytes (max {MAX_BYTES})", file=sys.stderr)
    with open(path, "rb") as f:
        head = f.read(33)
    if head[:8] == b"\x89PNG\r\n\x1a\n" and head[12:16] == b"IHDR":
        w, h = struct.unpack(">II", head[16:24])
        if w > MAX_WIDTH or h > MAX_HEIGHT:
            print(f"picture cap: entry.png is {w}x{h} (max {MAX_WIDTH}x{MAX_HEIGHT})", file=sys.stderr)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    check_image(src)
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
