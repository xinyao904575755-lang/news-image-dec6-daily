#!/usr/bin/env python3
"""Copy the pre-rendered front page to the output directory.

Standard library only. The image (entry.png) is rendered at build time
and committed alongside this program; this script only copies it.
"""
import os
import shutil
import sys


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or os.environ.get("OUTPUT_PATH")
        or "/output"
    )
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    # Validate the copy: it must be a whole PNG within the 1 MiB limit.
    with open(dst, "rb") as fh:
        head = fh.read(8)
    size = os.path.getsize(dst)
    if head != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("error: output is not a PNG file")
    if size > 1048576:
        raise SystemExit("error: output exceeds 1 MiB (%d bytes)" % size)
    print("wrote %s (%d bytes, PNG)" % (dst, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
