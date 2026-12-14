"""Pulse Check, 7:00 A.M. — alarm-clock excuse entry for make.fun.

Writes one funny line (180 of at most 200 characters), in the alarm
clock's own voice, to /output/entry.txt. Deterministic: the same
line on every run, no network, no randomness.
"""

import os

ENTRY = (
    "I did ring at 7:00; you slept through nine minutes so peacefully "
    "that I checked your pulse with my second hand, and before a "
    "9 a.m. meeting with your boss, you looked happier dead."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
