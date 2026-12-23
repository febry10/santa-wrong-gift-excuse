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
    # Competition limit: the excuse must be a single line of at most
    # 200 characters. Fail loudly here rather than writing an entry
    # the judges would reject.
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
