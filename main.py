#!/usr/bin/env python3
"""The Printer Excuse Open (make.fun): writes one excuse line.

The line goes to /output/entry.txt for the sealed gate (UTF-8, 1-160
characters) and is also printed to stdout.
"""

import os

LINE = (
    "It printed 90 pages of my kid's Minecraft wiki at 7 a.m. without "
    "blinking; page one of my contract, due at nine, it refuses on principle."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "entry line outside the gate"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
