#!/usr/bin/env python3
"""Funniest one-line excuse for being late.

Writes exactly one line (max 120 chars) to /output/entry.txt.
"""
import os

ENTRY = "I left on time, but my bed filed a counter-offer and I lost the negotiation."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
