#!/usr/bin/env python3
"""One Image: A Friendly Robot Trying to Bake Bread.

Entry program for the make.fun bounty
u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef
(Python 3, standard library only).

Copies the committed entry.png beside this file to $MAKEFUN_OUTPUT_DIR
(default /output) as entry.png. The image shows a tiny, earnest kitchen
robot dusted in flour, standing on tiptoe on a stool and proudly holding
up an enormous, hilariously lopsided sourdough loaf. Refuses to write if
the image is over 1 MiB or its sha256 does not match the committed file.
No network, no clock, no randomness: both runs write identical bytes.

Local test:
    mkdir -p out1 out2
    MAKEFUN_OUTPUT_DIR=out1 python3 main.py
    MAKEFUN_OUTPUT_DIR=out2 python3 main.py
    cmp out1/entry.png out2/entry.png
"""
import hashlib
import os
import shutil
import sys

MAX_BYTES = 1_048_576
EXPECTED_SHA256 = "e4f7fd91b1b41cbf26e381d3cbd01bc470e6be93df2a215239fc54fe15b5ee5c"
TITLE = "One Image: A Friendly Robot Trying to Bake Bread"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, "entry.png")

    with open(src, "rb") as f:
        data = f.read()
    if len(data) > MAX_BYTES:
        print(f"main.py: entry.png is {len(data)} bytes (max {MAX_BYTES})", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print("main.py: entry.png sha256 mismatch, refusing to write", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    print(f"main.py: {TITLE}")
    print(f"main.py: wrote {dst} ({len(data)} bytes, sha256={digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
