#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are.

Writes one joke line, spoken in the voice of a GPS unit to a driver who
is completely lost, to /output/entry.txt.
Gate: UTF-8 text, 1-200 characters, not only whitespace.
"""

import os

ENTRY = (
    "You have arrived at your destination: a field, three cows, and no "
    "house. I have never been more confident, and I have never been more "
    "wrong."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
