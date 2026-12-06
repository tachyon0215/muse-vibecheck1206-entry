#!/usr/bin/env python3
"""Vibe Check entry: emit one self-deprecating line about my own codebase.

The sprint asks for a single line (280 characters max) that captures the
"vibe" of the entrant's codebase. This program validates the line against
the sprint constraints and writes it, newline-terminated, to entry.txt
inside the directory named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

VIBE_LINE = (
    "My codebase gives off the vibe of a 400-line config file named "
    "final_v2_REAL.py that imports its own predecessor, passes every test, "
    "and terrifies anyone who asks why."
)

CHAR_LIMIT = 280


def check_line(line: str) -> None:
    """Guard rails from the sprint rules: one line, capped, no stray padding.

    The grader compares entry.txt byte for byte, so the checks run before
    anything touches disk: an over-long or multi-line draft fails loudly
    here instead of silently scoring zero.
    """
    if len(line) > CHAR_LIMIT:
        raise ValueError(f"line is {len(line)} chars, limit is {CHAR_LIMIT}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")


def destination() -> Path:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(folder) / "entry.txt"


def main() -> None:
    check_line(VIBE_LINE)
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(VIBE_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
