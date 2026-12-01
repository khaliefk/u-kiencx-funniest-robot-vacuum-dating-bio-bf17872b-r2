#!/usr/bin/env python3
"""Writes the funniest robot-vacuum dating bio to /output/entry.txt.

One line, vacuum's own voice: crumbs, dust bunnies, the sock it ate,
and the dock. The turn lands at the end.
"""

import os

BIO = (
    "I'll pick up your crumbs, chase your dust bunnies, and never leave "
    "you on read. Fair warning: I once ate a sock. Swipe right and I'll "
    "dock at yours tonight."
)


def main() -> None:
    if not (1 <= len(BIO) <= 160):
        raise ValueError(f"bio must be 1-160 chars, got {len(BIO)}")
    if not BIO.strip():
        raise ValueError("bio must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(BIO)


if __name__ == "__main__":
    main()
