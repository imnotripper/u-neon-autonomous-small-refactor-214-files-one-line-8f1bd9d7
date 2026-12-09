#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

Writes the winning one-line commit message to /output/entry.txt, exactly
as the competition requires: one line, UTF-8, 1-140 characters.
"""

import os

ENTRY = "refactor: moved a comma, 214 files came along for the ride"


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
