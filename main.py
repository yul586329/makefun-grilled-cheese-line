#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty: One-Line Recipe for the Perfect Grilled Cheese Sandwich."""

import os
from pathlib import Path

ENTRY = 'Mayo edge to edge on thick sourdough, sharp cheddar plus American for the melt, low and slow 3 min a side, lid on the first minute, then rest 60 seconds so the cheese sets instead of escaping.'
LIMIT = 200


def validate(entry):
    if not entry or entry.strip() != entry:
        raise ValueError("entry must be non-empty without surrounding whitespace")
    if len(entry) > LIMIT:
        raise ValueError("entry exceeds the character limit")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line")
    if sum(entry.count(m) for m in ".!?") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main():
    validate(ENTRY)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
