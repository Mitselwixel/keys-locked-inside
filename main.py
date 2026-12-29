#!/usr/bin/env python3
"""Keys locked inside: one-sentence excuse, written to /output/entry.txt.

The keys speak for themselves: tired of being treated as replaceable
while a spare waits under the mat, they lock themselves in and leave
their owner outside as the backup plan for once.
"""

import os

LINE = (
    "You keep a spare key under the mat like I'm replaceable, "
    "so tonight I locked myself in to see how you like being "
    "the backup plan."
)


def validate(line: str) -> None:
    """Guard the gate: exactly one sentence, 1-200 characters."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line length {len(line)} outside 1-200")
    if "\n" in line or not line.endswith("."):
        raise ValueError("line must be a single sentence ending in a period")
    if line.count(".") != 1:
        raise ValueError("line must contain exactly one sentence")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
