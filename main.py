"""Entrypoint for news-image-20261126 (Python 3.13, standard library only).

Copies the pre-rendered entry.png shipped in this repository to
$MAKEFUN_OUTPUT_DIR/entry.png. Pure copy: no network, no randomness,
no model calls — two runs write byte-identical files.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
