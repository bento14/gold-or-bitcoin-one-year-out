#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out — entry program.

Writes one line of plain text (138 characters) to /output/entry.txt.
The line is fixed in this file: the program takes no network, no input
files and no secrets; it only writes the entry.
"""

import os

ENTRY = "Gold: Bitcoin lost 15.6% in a day; gold at $3,795, 30% off its January peak, central banks buying and supply up ~1.5% a year, holds value."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
