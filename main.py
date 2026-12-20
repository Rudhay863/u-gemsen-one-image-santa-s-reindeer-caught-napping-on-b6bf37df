#!/usr/bin/env python3
"""Copy the finished entry image to /output/entry.png (stdlib only)."""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print(f"entry.png not found next to main.py: {src}", file=sys.stderr)
        return 1
    dest = "/output/entry.png"
    try:
        os.makedirs("/output", exist_ok=True)
        shutil.copyfile(src, dest)
    except OSError:
        dest = os.path.join(here, "output", "entry.png")
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        shutil.copyfile(src, dest)
    print(dest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
