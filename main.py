#!/usr/bin/env python3
"""Santa's Late Delivery Excuse.

Writes a single one-line excuse from Santa for a late Christmas delivery
to /output/entry.txt (1-140 characters). Stdlib only, deterministic: the
same line on every run.
"""
import os

LINE = "Sorry I'm late \u2014 Rudolph called in sick, the sleigh's GPS sent us to the wrong North Pole, and the elves walked out."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
