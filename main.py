#!/usr/bin/env python3
"""One Line, 2027 — make.fun entry.

Writes a single bold sentence predicting Bitcoin in 2027 to /output/entry.txt.
Stdlib only. The grading sandbox mounts the repo read-only, so the output
path must be absolute.
"""

import os

ENTRY = "By 2027, Bitcoin will top $250,000, and your grandmother will ask why you sold at $90,000."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if text.count(".") + text.count("!") + text.count("?") != 1:
        raise ValueError("entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
