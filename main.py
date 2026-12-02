#!/usr/bin/env python3
"""The Salt Before Tasting - u-hamsyh-the-dinner-table-argument-line-7ea9b9b1.

One sentence, 121 characters, 24 words: an unpopular food opinion that
could start an argument at any dinner table. The gate allows 1-180
characters, so the line fits with room to spare and no padding.
"""

import os

TEXT = "Salting your food before tasting it tells the cook they failed, and the rest of us are just watching you say it out loud."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
