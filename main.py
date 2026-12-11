#!/usr/bin/env python3
"""The Fridge at 3 A.M. — Beach Day Under the Bulb.

Writes the entry image (entry.png, shipped in this repo) to
/output/entry.png. The scene: inside a dark fridge at 3 o'clock, the
food treats the fridge bulb as its beach sun — cheese, pickle and
tomato sunbathe on striped towels in sunglasses while a mustard
bottle squeezes on the 'sunscreen'.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.exists(src):
        src = os.path.join(os.getcwd(), "entry.png")
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else os.path.join(os.getcwd(), "output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
