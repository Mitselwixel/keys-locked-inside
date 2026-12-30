#!/usr/bin/env python3
"""Write the house key's one-sentence excuse to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Sorry, I locked myself in and left you on the porch because you were "
    "about to take me to the gym in a sock again, and even a house key has "
    "a breaking point shaped exactly like damp cotton."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
