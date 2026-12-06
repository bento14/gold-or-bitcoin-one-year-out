#!/usr/bin/env python3
"""Gold or Bitcoin, one year out — v2 (second editing pass).

Same 137-character verdict as the first pass, assembled from its
semantic parts instead of one literal: the pick, the supply-flow
comparison that justifies it, and the drawdown risk it carries.
"""

import os

PARTS = {
    "pick": "Bitcoin",
    "mechanism": "issuance under 1% a year beats gold mining at ~1.6%",
    "claim": "the scarcer asset holds value best",
    "risk": "if you can ride out a 30% drawdown",
}


def build_line(parts):
    head = "{pick}: {mechanism}, so {claim}".format(**parts)
    return "{head} \u2014 {risk}.".format(head=head, risk=parts["risk"])


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_line(PARTS))


if __name__ == "__main__":
    main()
