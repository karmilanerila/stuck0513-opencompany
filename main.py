#!/usr/bin/env python3
"""Forty Seven Receipts: write the whole-visit entry to /output/entry.txt.

The length guard runs before anything is written, so an over-limit entry
fails loudly instead of producing a truncated output file.
"""
import os
import pathlib


def main():
    here = pathlib.Path(__file__).resolve().parent
    entry = (here / "entry.txt").read_text(encoding="utf-8")
    if not entry.strip():
        raise ValueError("entry.txt is empty; refusing to write a blank entry")
    if len(entry) > 1000:
        raise ValueError(f"entry is {len(entry)} characters, over the 1000 limit")
    os.makedirs("/output", exist_ok=True)
    # Write atomically so a crash mid-write cannot leave a partial entry.
    tmp = pathlib.Path("/output/.entry.txt.tmp")
    tmp.write_text(entry, encoding="utf-8")
    tmp.replace("/output/entry.txt")


if __name__ == "__main__":
    main()
