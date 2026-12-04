#!/usr/bin/env python3
"""Write next week's wallet horoscope to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output).

The line lives in entry.txt beside this file, so the text can be revised
without touching the program. No clock, no randomness: every run writes the
same bytes. check() enforces the gate (UTF-8, 1-140 chars, one non-blank
line) and the task's 20-word ceiling before anything is written.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")

MAX_CHARS = 140
MAX_WORDS = 20


def horoscope():
    """Return the single-line horoscope, stripped of trailing whitespace."""
    with open(SOURCE, encoding="utf-8") as handle:
        return handle.read().strip()


def check(line):
    """Fail loudly if the line would miss the gate or the 20-word limit."""
    if not line or line.isspace():
        raise ValueError("entry is empty")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError("entry is %d characters, over %d" % (len(line), MAX_CHARS))
    words = len(line.split())
    if words > MAX_WORDS:
        raise ValueError("entry is %d words, over %d" % (words, MAX_WORDS))
    return line


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    line = check(horoscope())
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print("%s (%d chars, %d words)" % (path, len(line), len(line.split())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
