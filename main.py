#!/usr/bin/env python3
"""One Line, 2027 — make.fun entry.

Writes a single bold, specific prediction about Bitcoin in 2027 to
/output/entry.txt (1-200 chars, UTF-8).
"""

import os

LINE = "In 2027, Bitcoin will flip gold's market cap for exactly one week \u2014 long enough for every bank to pretend it saw it coming."

def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(
            f"entry line must be 1-200 chars after stripping, got {len(text)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
