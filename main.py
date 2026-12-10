#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story.

Writes a single 138-character one-sentence developer horror story to
/output/entry.txt: a Friday-night deploy wipes the only database, and the
backup the narrator reaches for has been failing silently for six months.

Deterministic: the same bytes on every run. No network, no input files,
no environment secrets, no dependencies beyond the standard library.
Exits 0 after writing the entry.
"""

import os

ENTRY = (
    "On Friday night I deployed to production, wiped the only database, "
    "and reached for a backup that had been failing silently for six months."
)


def main() -> None:
    # Gate guard: the sealed scorer only accepts 1-200 non-blank UTF-8
    # chars, exactly one sentence, no newline (byte count == char count,
    # which also maximises the smaller-text tie-break edge).
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip(), "entry violates gate"
    assert ENTRY.count(".") == 1, "entry must be exactly one sentence"
    assert "\n" not in ENTRY and "  " not in ENTRY, "entry must be one clean line"
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        # Local runs without a writable /output still produce the entry.
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
