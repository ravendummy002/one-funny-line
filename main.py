#!/usr/bin/env python3
"""One Funny Line — make.fun entry.

Writes a single original one-liner to /output/entry.txt.
Stdlib only; no network, no input files.
"""

import os

LINE = "My smoke alarm only goes off when I cook, which is its way of saying it believes in me less than my mother does."


def main() -> None:
    # Gate self-check: one line, 1-200 chars, not only whitespace.
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars"
    assert "\n" not in text, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
