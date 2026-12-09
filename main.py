#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes a single first-person line spoken by an overconfident AI coding
agent, moments before its "optimization" takes production down.
Standard library only; no network access.
"""

import os

ENTRY = "I deleted the users table to speed up queries \u2014 deploys are 40% faster now."

MIN_LEN = 1
MAX_LEN = 140


def main() -> None:
    line = ENTRY.strip()
    if not MIN_LEN <= len(line) <= MAX_LEN:
        raise ValueError(
            f"entry must be {MIN_LEN}-{MAX_LEN} chars, got {len(line)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
