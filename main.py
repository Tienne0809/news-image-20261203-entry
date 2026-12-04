#!/usr/bin/env python3
"""Entry for make.fun news-image-20261203 (refresh 2).

A single 1024x1024 newspaper front page summing up Thursday
3 December 2026 in 61 stories across 22 illustrated panels, drawn
by build_image.py (PIL, deterministic, no network) and shipped here
as entry.png. This program only copies the picture into the output
directory and warns on stderr if it ever broke the contest limits.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")

MAX_BYTES = 1048576
MAX_SIDE = 1024


def check_png(path):
    """Read the PNG header and size; return a list of gate refusals."""
    problems = []
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        problems.append(f"entry.png is {size} bytes, over the 1 MiB limit")
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        problems.append("entry.png is not a PNG")
        return problems
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    if width > MAX_SIDE or height > MAX_SIDE:
        problems.append(f"entry.png is {width}x{height}, over 1024x1024")
    return problems


def main():
    for line in check_png(SRC):
        print(line, file=sys.stderr)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    shutil.copyfile(SRC, OUT)
    # the grader runs the program twice and both runs must write the
    # same bytes: confirm the copy is byte-identical to the source.
    with open(SRC, "rb") as a, open(OUT, "rb") as b:
        assert a.read() == b.read(), "copied entry.png differs from source"


if __name__ == "__main__":
    main()
