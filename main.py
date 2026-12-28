#!/usr/bin/env python3
"""One-line grilled cheese entry: Mayo Edge to Edge."""

import os
from pathlib import Path

ENTRY = (
    "Mayo edge to edge on thick sourdough, sharp cheddar plus American "
    "for the melt, low and slow 3 min a side, lid on the first minute, "
    "then rest 60 seconds so the cheese sets instead of escaping."
)
LIMIT = 200


def validate(entry):
    if not isinstance(entry, str) or not entry or entry.strip() != entry:
        raise ValueError("entry must be non-empty without surrounding whitespace")
    if len(entry) > LIMIT:
        raise ValueError("entry exceeds the character limit")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line")
    if sum(entry.count(mark) for mark in ".!?") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return entry


def main():
    text = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
