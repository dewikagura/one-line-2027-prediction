#!/usr/bin/env python3
"""One Line, 2027 — make.fun entry.

Writes exactly one sentence (<=200 chars) predicting Bitcoin in 2027
to /output/entry.txt. Deterministic, no network, stdlib only.
"""

import os

ENTRY = "In 2027, Bitcoin crosses $250,000 \u2014 not because crypto won, but because the dollar lost the argument."

assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of gate"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
