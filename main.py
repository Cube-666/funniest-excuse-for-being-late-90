#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late — make.fun bounty entry.

Writes a single-line excuse (1-200 characters) to /output/entry.txt
and prints it with its character count.
"""

import os
import sys

ENTRY = (
    "Sorry I'm late — a stranger asked me for directions, "
    "I gave them confidently, then followed them out of curiosity."
)


def main() -> int:
    text = ENTRY.strip()
    if "\n" in text or "\r" in text:
        print("Error: entry must be exactly one line.", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 200:
        print(
            f"Error: entry must be 1-200 characters, got {len(text)}.",
            file=sys.stderr,
        )
        return 1

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")

    print(text)
    print(f"Character count: {len(text)}/200")
    print("Written to: /output/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
