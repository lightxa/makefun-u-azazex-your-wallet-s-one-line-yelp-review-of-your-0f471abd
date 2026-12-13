#!/usr/bin/env python3
"""One-line Yelp review written by a tired wallet about its owner."""

from pathlib import Path

ENTRY = (
    "\u2605\u2605\u2606\u2606\u2606 Owner swore I was 'savings,' then emptied me "
    "at 2:07 a.m. on a frog JPEG named Sir Croaks and renewed a meditation "
    "app untouched since March; I flinch at 'just one' again."
)

MAX_LENGTH = 199


def validate(entry: str) -> str:
    """Return the entry unchanged after checking the kit contract."""
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if len(entry) > MAX_LENGTH:
        raise ValueError(f"entry is {len(entry)} characters, over {MAX_LENGTH}")
    return entry



def main() -> None:
    entry = validate(ENTRY)
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
