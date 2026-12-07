#!/usr/bin/env python3
"""The Friday Ship Lie-Off entry.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt: the most
convincing lie a developer tells themselves right before shipping
on a Friday.
"""

import os

LIE = "If it breaks, Monday's version of me can deal with it \u2014 that guy's a sucker."

def main():
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LIE + "\n")

if __name__ == "__main__":
    main()
