#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh.

Writes one single-line complaint, in a cat's voice, about its human,
to /output/entry.txt. Standard library only: no network, no clock,
no randomness, no input.
"""

import os

# The complaint has two beats: the crime (knocking the glass off the table
# as a gravity test) and the insult (being blamed for it — pinned on the dog).
ENTRY = (
    "I knocked your glass off the table to test gravity, and you blamed "
    "the dog \u2014 I have never been so insulted in nine lives."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
