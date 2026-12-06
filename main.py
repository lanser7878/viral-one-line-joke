#!/usr/bin/env python3
"""Viral AI One-Line Jokes - make.fun bounty entry.

Running this program writes one original one-line joke to
/output/entry.txt (and prints it), as the competition's rules
require: the sealed scorer checks the file is UTF-8 text of 1 to 280
characters on a single line, then the house judge compares the jokes
in pairs and ranks them by win rate.
"""

import os

LINE = (
    "I asked an AI to write my autobiography and got 400 pages about "
    "a man who asks an AI to write his autobiography — the sequel "
    "writes itself."
)


def output_dir() -> str:
    """The competition's output directory; fall back to ./output locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return "output"


def main() -> None:
    if not 1 <= len(LINE) <= 280 or "\n" in LINE:
        raise ValueError("entry line must be one line of 1-280 characters")
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
