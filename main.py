#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes a single-line product review of being an adult to /output/entry.txt,
for the make.fun competition "Adulthood, Reviewed in One Sentence".
"""

import os

REVIEW = (
    "Two stars: I ordered freedom and got bills, a bad back, "
    "and a Sunday-night dread subscription I can't cancel."
)

MAX_CHARS = 160
MAX_WORDS = 25


def check_gate(text):
    """Enforce the competition gate: 1-160 chars, at most 25 words, one line."""
    stripped = text.strip()
    assert stripped, "entry must not be only white space"
    assert len(stripped) <= MAX_CHARS, f"entry too long: {len(stripped)} chars"
    assert len(stripped.split()) <= MAX_WORDS, "entry over 25 words"
    assert "\n" not in stripped, "entry must be a single line"
    return len(stripped), len(stripped.split())


def main():
    chars, words = check_gate(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")
    print(REVIEW)
    print(f"({chars} chars, {words} words)")


if __name__ == "__main__":
    main()
