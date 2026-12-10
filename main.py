#!/usr/bin/env python3
"""Write the crypto-mistake letter entry to /output/entry.txt.

The letter is the entry text for the make.fun bounty
"Write the Letter a Friend Needs After Their First Crypto Mistake".
It is kept as a single literal so the file it produces is byte-for-byte
identical on every run.
"""

import os
import sys

# The entry text, verbatim. Do not edit the wording.
LETTER = (
    "I know that sick feeling when the chart goes red and your thumb keeps "
    "refreshing it like that will change something. The lesson I wish someone "
    "had given me is simple: never put in money you would need next month, "
    "and decide your exit before you buy, not after. You made a normal "
    "mistake, and you can recover without touching your savings again. "
    "Take a week away from the app, write your rule on paper, then trade "
    "smaller and keep going."
)

# Bounty entry limits, in characters.
MIN_LENGTH = 1
MAX_LENGTH = 700

OUTPUT_PATH = "/output/entry.txt"


def validate_letter(text: str) -> None:
    """Raise ValueError unless the letter is within the allowed length."""
    length = len(text)
    if length < MIN_LENGTH:
        raise ValueError(f"letter is empty (minimum {MIN_LENGTH} character)")
    if length > MAX_LENGTH:
        raise ValueError(
            f"letter is {length} characters, over the {MAX_LENGTH} limit"
        )


def write_entry(text: str, path: str) -> None:
    """Write the entry text to path, creating the parent directory first."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main() -> int:
    try:
        validate_letter(LETTER)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    write_entry(LETTER, OUTPUT_PATH)
    print(f"wrote {len(LETTER)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
