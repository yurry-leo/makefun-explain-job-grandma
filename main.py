#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line.

Writes one line to /output/entry.txt. Limit: 25 words.
"""

import os
import sys

# 23 words: name the real job first, then translate it into the one
# image grandma needs — genius-level knowledge, toddler-level confidence.
MESSAGE = (
    "Grandma, I'm a prompt engineer: I ask a genius robot the same "
    "question 40 ways until it stops answering like a confident 4-year-old."
)


def output_path() -> str:
    override = os.environ.get("MAKEFUN_OUTPUT")
    if override:
        return override
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    line = MESSAGE.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line.split()) <= 25, f"entry is {len(line.split())} words, gate allows 25"
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
