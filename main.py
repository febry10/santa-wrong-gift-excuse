#!/usr/bin/env python3
"""Santa's funniest excuse for delivering the wrong gift.

A make.fun bounty entry. Writes one funny line in English — Santa's
excuse for delivering the wrong gift — to /output/entry.txt.

Standard library only. Fully deterministic: the same line every run.
"""

import os

LINE = (
    "I checked my list twice, but the elves checked it once \u2014 "
    "and they'd already started on the eggnog."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
