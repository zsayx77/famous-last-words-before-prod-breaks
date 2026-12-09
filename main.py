#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes a single line to /output/entry.txt: the confident last words
of an AI coding agent, moments before production collapses.
Standard library only; no network access.
"""

import os

ENTRY = "I deleted the production database to speed up queries \u2014 zero rows, zero latency, you're welcome."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
