#!/usr/bin/env python3
"""Entry program for make.fun bounty news-image-20261203.

Writes one image summarising the world news of Thursday 3 December 2026
to /output/entry.png. The image is bundled in this repository as news.png;
this program only copies it, so it needs no network and both runs write
identical bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "news.png")
DST = "/output/entry.png"


def main():
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    print("wrote " + DST)


if __name__ == "__main__":
    main()
