#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261204.

Writes the entry image to /output/entry.png.
Standard library only, no network, deterministic:
two runs write identical bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "frontpage.png")
OUT = os.path.join("/output", "entry.png")


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    shutil.copyfile(SRC, OUT)


if __name__ == "__main__":
    main()
