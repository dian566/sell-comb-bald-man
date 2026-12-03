#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — writes one sales line to /output/entry.txt.

One line, at most 199 characters, selling a comb to a bald man: the pitch is
dead straight, the joke is the mismatch — buy now for the hair you will grow.
"""

import os

ENTRY = "Our $4.99 comb — buy it today for the hair you'll grow tomorrow: every comeback starts with the right tools, and yours starts at the scalp."

def main():
    # The gate wants 1-199 UTF-8 characters, not only whitespace, on a single line;
    # the closer ("yours starts at the scalp") only lands if the sentence stays intact.
    # A pitch needs conviction too: the line must name the thing and a price.
    if "comb" not in ENTRY.lower():
        raise ValueError("entry must name the product being sold")
    if "$" not in ENTRY:
        raise ValueError("entry must give a price")
    if len(ENTRY.encode("utf-8")) > 199 * 4:
        raise ValueError("entry is unexpectedly long in UTF-8 bytes")
    stripped = ENTRY.strip()
    if stripped != ENTRY:
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not 1 <= len(ENTRY) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(ENTRY)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read it back: the file on disk must be byte-identical to the entry.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        if f.read() != ENTRY:
            raise ValueError("written entry does not match")

if __name__ == "__main__":
    main()
