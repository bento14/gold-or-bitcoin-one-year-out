#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out — entry program.

The entry is one fixed line of plain text (138 characters). This program
assembles it from its three claims and writes it to /output/entry.txt.
It takes no input, makes no network calls and reads no secrets.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")

# The three claims behind the call, kept separate so each can be read
# and checked on its own. Joined in order they form the entry line.
CLAIMS = (
    "Gold: Bitcoin lost 15.6% in a day; gold at $3,795, 30% off its "
    "January peak,",
    "central banks buying and supply up ~1.5% a year, holds value.",
)


def build_entry():
    """Assemble the single entry line from its claims.

    The claims are joined with single spaces; the result is checked
    against the competition's one-line length before it is written.
    """
    line = ""
    for claim in CLAIMS:
        line = claim if not line else line + " " + claim
    if len(line) != 138:
        raise ValueError(f"entry line is {len(line)} chars, expected 138")
    return line


def main():
    line = build_entry()
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
