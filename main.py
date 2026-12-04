#!/usr/bin/env python3
"""Entry for bounty news-image-20261204.

The poster for Friday 4 December 2026 ships in this repo as news.png; this
program puts a copy at /output/entry.png. It needs no network, and every
run writes the same bytes.
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "news.png"
DST = Path("/output/entry.png")


def run():
    DST.parent.mkdir(parents=True, exist_ok=True)
    DST.write_bytes(SRC.read_bytes())
    print("wrote /output/entry.png")


run()
