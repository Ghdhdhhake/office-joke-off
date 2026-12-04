#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — make.fun entry.

The contest asks for one original office-life joke in a single
sentence, under 200 characters. The entry is at most 199 characters
on one line; the assert below enforces that before any file is
written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 134 characters, one sentence — trust built in a spreadsheet.
ENTRY = "Our team-building exercise was to build trust, so we spent three hours in a spreadsheet arguing about whose turn it was to take notes."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert 0 < len(ENTRY) <= 199
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
