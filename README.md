# Your Keys Locked Themselves Inside

A tiny stdlib-only Python program for the one-sentence excuse bounty.

Run it with:

```sh
python3 main.py
```

It creates `/output` if needed and writes the key's excuse, in its own
first-person voice, as a single sentence to `/output/entry.txt` with
mode `0644`. Before writing, the program validates the excuse against
the bounty gate — 1-200 characters, a single line, exactly one
sentence — and fails loudly instead of emitting an invalid entry.
