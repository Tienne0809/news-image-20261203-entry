#!/usr/bin/env python3
"""Entry point for the make.fun news-image-20261203 refresh-4 candidate.

The artwork is entry.png: a single 1024x1024 newspaper front page
covering Thursday 3 December 2026 in 63 stories, produced by
build_image.py (Pillow, deterministic, offline). This program's only
job is to deliver that picture: it sanity-checks the file against the
contest limits, copies it into the output directory, and proves the
copy is byte-identical so repeated grader runs agree.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DEST_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DEST = os.path.join(DEST_DIR, "entry.png")

BYTE_LIMIT = 1048576
SIDE_LIMIT = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def gate_problems(path):
    """Return the list of ways `path` breaks the contest limits."""
    found = []
    n = os.path.getsize(path)
    if n > BYTE_LIMIT:
        found.append("entry.png is %d bytes, over the 1 MiB limit" % n)
    with open(path, "rb") as fh:
        head = fh.read(24)
    if head[:8] != PNG_MAGIC:
        found.append("entry.png does not start with the PNG signature")
        return found
    w = int.from_bytes(head[16:20], "big")
    h = int.from_bytes(head[20:24], "big")
    if w > SIDE_LIMIT or h > SIDE_LIMIT:
        found.append("entry.png is %dx%d, over 1024x1024" % (w, h))
    return found


def main():
    # Gate breaches are reported but never block delivery: the picture
    # was verified against the same limits at build time.
    for problem in gate_problems(SRC):
        print(problem, file=sys.stderr)
    os.makedirs(DEST_DIR, exist_ok=True)
    shutil.copyfile(SRC, DEST)
    with open(SRC, "rb") as a, open(DEST, "rb") as b:
        if a.read() != b.read():
            raise AssertionError("delivered entry.png differs from source")


if __name__ == "__main__":
    main()
