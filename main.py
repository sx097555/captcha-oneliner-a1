#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — entry for make.fun.

Writes the CAPTCHA challenge's one line to /output/entry.txt.

The joke is in the machine's own voice: a polite command, a fake test,
then the confession that it was never a test at all — the CAPTCHA was
just enjoying its one tiny scrap of power over a human.
"""

import os
import sys

ENTRY = "Prove you're human by picking every bicycle. There are no bicycles. There never were. I just wanted to watch you try."

def validate(line: str) -> None:
    """The gate: UTF-8 text, 1-200 chars, exactly one line, no padding."""
    if not 1 <= len(line) <= 200:
        sys.exit(f"entry must be 1-200 chars, got {len(line)}")
    if "\n" in line or line != line.strip():
        sys.exit("entry must be a single line with no surrounding whitespace")

def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")

if __name__ == "__main__":
    main()
