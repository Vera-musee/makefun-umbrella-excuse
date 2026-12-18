#!/usr/bin/env python3
# The umbrella explains its absence, with receipts.
import os
import sys
from pathlib import Path

EXPLANATION = "You left me in a taxi, lent me to a stranger, and still expected me to show up in the rain like family."
CEILING = 280


def scrutinize(text):
    # Present, bounded, single-line, full stop at the end.
    problems = []
    if not text.strip():
        problems.append("empty")
    if len(text) > CEILING:
        problems.append("too long")
    if "\n" in text:
        problems.append("multiline")
    if not text.endswith("."):
        problems.append("no period")
    if problems:
        raise ValueError(", ".join(problems))


def shelter():
    # OUTPUT_DIR, then MAKEFUN_OUTPUT_DIR, then /output.
    return Path(os.getenv("OUTPUT_DIR") or os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")


def main():
    scrutinize(EXPLANATION)
    folder = shelter()
    folder.mkdir(parents=True, exist_ok=True)
    folder.joinpath("entry.txt").write_text(EXPLANATION + "\n", encoding="utf-8")
    print(EXPLANATION)
    return 0


if __name__ == "__main__":
    sys.exit(main())
