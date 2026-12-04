#!/usr/bin/env python3
"""news-image-20261204 rev-1 entrypoint.

Writes the pre-drawn one-page newspaper image for Friday 4 December 2026
to $MAKEFUN_OUTPUT_DIR/entry.png. The image itself is bundled in this
repository as image.png; this program only validates it and copies it, so
both grader runs produce byte-identical output. Standard library only, no
network, no clock, no randomness.
"""
import os
import shutil
import struct
import sys

EXPECTED_W = 1024
EXPECTED_H = 1024
MAX_BYTES = 1048576


def fail(msg):
    sys.stderr.write("error: %s\n" % msg)
    return 1


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return fail("MAKEFUN_OUTPUT_DIR is not set")
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "image.png")
    if not os.path.isfile(src):
        return fail("image.png not found next to main.py")
    with open(src, "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        return fail("image.png is %d bytes, over the 1 MiB limit" % len(data))
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return fail("image.png is not a PNG file")
    if len(data) < 33 or data[12:16] != b"IHDR":
        return fail("image.png has no IHDR chunk")
    if data[-8:-4] != b"IEND":
        return fail("image.png has no trailing IEND chunk")
    w, h = struct.unpack(">II", data[16:24])
    if (w, h) != (EXPECTED_W, EXPECTED_H):
        return fail("image.png is %dx%d, expected 1024x1024" % (w, h))
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    with open(dst, "rb") as fh:
        copied = fh.read()
    if copied != data:
        return fail("copied entry.png differs from image.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
