#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes the chosen one-line warning to /output/entry.txt.
Deterministic, no network, reads nothing outside the repo.

The line is a warning from the future: a small trade, sized at 800
shares, snowballs into a margin call eleven days later, and the cost
lands on someone else — Ana, silently pawning her grandmother's ring.
"""

import os

# The entry line: one sentence, second person, present tense at the
# moment of the trade, then a cut eleven days forward to the cost.
# The three string literals join into a single sentence; the final
# period closes the warning, not the trade.
ENTRY = (
    "Your finger is hovering over 800 shares at $17.50, but in 11 days "
    "Ana will pawn her grandmother's ring to cover the margin call, "
    "and she will never tell you."
)


def main() -> None:
    # Create /output if needed, then write the line exactly once.
    # The trailing newline is the only addition to ENTRY, so the
    # output is byte-identical on every run.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
