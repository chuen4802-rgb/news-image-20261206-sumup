"""Copy the finished Sunday front page to /output/entry.png.

The front page image (entry.png) was rendered beforehand and is stored
next to this file. This program only copies it into the scorer's output
directory using the Python standard library, so it runs in the pinned
scorer image (python:3.13-slim) without any third-party package.

Usage: python3 main.py [output_path]
Default output is /output/entry.png (falls back to ./entry.png when
/output is not writable). The copy is byte-for-byte identical, so
repeated runs produce identical bytes.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1024 * 1024
MAX_DIM = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def png_size(path):
    """Return (width, height) from the PNG IHDR chunk."""
    with open(path, "rb") as f:
        head = f.read(33)
    if head[:8] != PNG_MAGIC:
        raise ValueError("not a PNG file: bad magic")
    if head[12:16] != b"IHDR":
        raise ValueError("not a PNG file: missing IHDR")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main(argv):
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out = argv[1] if len(argv) > 1 else "/output/entry.png"

    width, height = png_size(src)
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError("entry.png too large: %dx%d" % (width, height))
    if os.path.getsize(src) > MAX_BYTES:
        raise ValueError("entry.png over 1 MiB")

    try:
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        shutil.copyfile(src, out)
    except OSError:
        out = "entry.png"
        shutil.copyfile(src, out)

    print("wrote", out, (width, height), os.path.getsize(out))


if __name__ == "__main__":
    main(sys.argv)
