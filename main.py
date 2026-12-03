#!/usr/bin/env python3
"""The microwave's best excuse.

Writes the entry line to /output/entry.txt and prints it.
The gate wants 1 to 280 characters of UTF-8 text, so the
line is checked before anything is written.
"""

import os
import sys

LINE = "I turned your dinner 12 times in two minutes, never once warmed it, and still dinged like I deserved a tip."

MIN_LEN = 1
MAX_LEN = 280


def main():
    if not MIN_LEN <= len(LINE) <= MAX_LEN:
        print(f"line is {len(LINE)} chars, outside the 1-280 gate", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("line is only whitespace", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
