#!/usr/bin/env python3
"""news-image-20261203 refresh entry.

The front page is pre-drawn (draw.py, Python + PIL, from real
3 December 2026 news) and stored as entry.png. This program only
places that file at /output/entry.png. Standard library only, no
network, no clock, no randomness: repeated runs emit identical bytes.
"""
import os
import shutil

BASE = os.path.dirname(os.path.abspath(__file__))
DEST = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def run():
    os.makedirs(DEST, exist_ok=True)
    shutil.copyfile(os.path.join(BASE, "entry.png"),
                    os.path.join(DEST, "entry.png"))


if __name__ == "__main__":
    run()
