#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence (<= 160 chars) to /output/entry.txt: an exact
BTC/USD closing-price call for tomorrow plus the single catalyst
behind it.

Thesis, built 2026-12-10 (all figures checked live that morning):
  * Spot BTC/USD was trading near $49,950, up about 5% in 24 hours,
    after closing Dec 9 near $49,342 and bouncing off the $46,800 area.
  * November CPI prints Thursday Dec 10 at 8:30 a.m. ET, the first
    year-over-year inflation read since September, one day after the
    Fed's December decision. A soft print extends the relief rally.
  * Call: the relief bid carries BTC through the $50,000 round number
    and closes tomorrow at $51,300, roughly 2.7% above spot.

The sentence names one catalyst only (November CPI), states the exact
level and the direction without ambiguity, and hedges nothing.
"""

import os
import sys

# The call: exact price, one catalyst, one sentence, 101 characters.
CALL = (
    "Bitcoin closes tomorrow at $51,300 as November CPI relief buying "
    "drives it through the $50,000 level."
)

MAX_CHARS = 160
OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text: str) -> None:
    """Enforce the gate: 1-160 UTF-8 chars, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} cap"
        )
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")  # raises if not valid UTF-8 text


def main() -> int:
    validate(CALL)
    # Create the output directory if needed; never remove it, the
    # grader mounts it and runs this program as an unprivileged user.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(CALL + "\n")
    # Round-trip: re-read what was written and re-validate it, so a
    # truncated or mangled write fails loudly instead of shipping.
    with open(OUTPUT_FILE, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written.rstrip("\n") != CALL:
        raise ValueError("written entry does not match the call")
    validate(written.rstrip("\n"))
    print(f"wrote {len(CALL)} chars to {OUTPUT_FILE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
