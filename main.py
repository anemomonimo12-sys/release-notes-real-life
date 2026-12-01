#!/usr/bin/env python3
"""Release Notes From Real Life — one brutally honest changelog line.

Writes exactly one changelog line to /output/entry.txt. The line is a
static string: deterministic, no network, no randomness, no reads
outside this repository.
"""

import os

LINE = (
    "v1.4.2: Alarm snoozed 4 times before 07:12. "
    "Root cause: the snooze button works. "
    "[BUG-2214] No fix planned."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
