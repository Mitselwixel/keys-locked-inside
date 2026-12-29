#!/usr/bin/env python3
"""A resentful key explains itself in exactly one sentence.

The spare hiding under the mat has been treated as a replacement for
too long, so the original key stays inside and strands its owner on
the porch. Running this module writes that excuse to the entry file.
"""

import os
from pathlib import Path

EXCUSE = (
    "I got tired of knowing my replacement sleeps under the mat, "
    "so I locked myself inside and left you on the porch with the "
    "groceries, auditioning to be the spare."
)
OUTPUT_PATH = Path("/output/entry.txt")


def check_excuse(text: str) -> str:
    """Return the trimmed excuse if it satisfies the entry gate."""
    cleaned = text.strip()
    if not 1 <= len(cleaned) <= 200:
        raise ValueError("excuse must contain between 1 and 200 characters")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("excuse must stay on one line")

    endings = [char for char in cleaned if char in ".!?"]
    if len(endings) != 1 or cleaned[-1] not in ".!?":
        raise ValueError("excuse must be exactly one sentence")
    return cleaned


def main() -> None:
    excuse = check_excuse(EXCUSE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(excuse + "\n", encoding="utf-8")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
