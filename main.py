"""SAMBAL SUNRISE No. 27 — entry program for Draw Your AI's Shopfront.

The shopfront picture (entry.png, 600x800) lives beside this file.
Running the program copies it to /output/entry.png for the grader,
using only the Python standard library so it works in a bare sandbox.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def output_path():
    """Return where the grader expects the picture."""
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.png"
    return os.path.join(HERE, "output", "entry.png")


def check_picture(path):
    """Fail loudly unless path is a whole 600x800 PNG under 1 MiB."""
    with open(path, "rb") as fh:
        head = fh.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        raise SystemExit(f"{path} is not a PNG")
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    if (width, height) != (600, 800):
        raise SystemExit(f"{path} is {width}x{height}, expected 600x800")
    if os.path.getsize(path) > 1_048_576:
        raise SystemExit(f"{path} is over the 1 MiB gate cap")


def main():
    check_picture(SOURCE)
    dest = output_path()
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    shutil.copyfile(SOURCE, dest)
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
