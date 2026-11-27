#!/usr/bin/env python3
"""Entry for make.fun contest "The Printer Finally Answers".

Writes the entry line to entry.txt under MAKEFUN_OUTPUT_DIR (default /output).

Gate (from the contest RULES.txt): /output/entry.txt must be UTF-8 text of
1 to 240 characters, a single line, and not only whitespace. This program
enforces that gate with asserts before writing, and writes no trailing
newline.

Why this line fits the brief: the contest asks what the printer would say
if it finally answered back. The line lets the printer explain itself at
last -- the infamous last-page jam is not a malfunction but a grievance:
the last page is the only one anyone ever reads, so the jam is the
printer's one way of making its human actually feel something. The
sabotage turns out to be a bid for attention.
"""
import os

ENTRY = "You want to know why I jam on the last page? Because it's the only page you ever read, and I wanted you to feel something."


def main():
    assert 1 <= len(ENTRY) <= 240, "entry must be 1-240 characters"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
