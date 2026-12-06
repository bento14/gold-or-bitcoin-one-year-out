#!/usr/bin/env python3
"""Gold or Bitcoin, one year out — v2.

Writes one line of plain text to /output/entry.txt: the pick
(Bitcoin) and the reason (its new-supply growth now trails gold
mining's), plus the risk the pick carries.
"""

import os

LINE = "Bitcoin: issuance under 1% a year beats gold mining at ~1.6%, so the scarcer asset holds value best \u2014 if you can ride out a 30% drawdown."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
