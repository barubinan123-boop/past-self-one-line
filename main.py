#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes the chosen one-line warning to /output/entry.txt.
Deterministic, no network, reads nothing outside the repo.
"""

import os

ENTRY = (
    "Your finger is hovering over 800 shares at $17.50, but in 11 days "
    "Ana will pawn her grandmother's ring to cover the margin call, "
    "and she will never tell you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
