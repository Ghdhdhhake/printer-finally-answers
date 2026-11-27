#!/usr/bin/env python3
"""Entry for make.fun contest "The Printer Finally Answers".

Writes the entry line to entry.txt under MAKEFUN_OUTPUT_DIR (default /output).
Gate: UTF-8 text, 1-240 characters, single line, not only whitespace.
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
