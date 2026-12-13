#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason — make.fun entry.

Writes one line to /output/entry.txt: one exact BTC price in USD for next
Friday (18 Dec 2026) and one market-based reason. No trailing newline;
95 characters, inside the 160-character gate.

How the call is built — one number, one reason, nothing else:
- "$51,400": one exact dollar number. Not a range, not a direction, not a
  percent — a price the Friday print can confirm or refute.
- "spot ETF inflows keep absorbing new supply faster than miners can sell
  it": one concrete market mechanism — flows against new supply — not a
  mood, a slogan, or a promise of profit.
- Context: BTC near $48,214 on 12 Dec, so $51,400 is +6.6% in a week:
  specific and checkable, with no hedging in either direction.
"""

import os

# The line is assembled from its parts so the number and the reason are
# each visible on their own.
PRICE = "$51,400 next Friday: "
REASON = (
    "spot ETF inflows keep absorbing new supply faster "
    "than miners can sell it."
)

LINE = PRICE + REASON

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def validate(text: str) -> None:
    """Gate checks: one line, 1-160 chars, one price, one reason.

    The single colon is the seam between the number and its reason: one
    price, one reason, and nothing after the reason to hedge with.
    """
    assert 1 <= len(text) <= MAX_CHARS, "line must be 1-160 characters"
    assert "\n" not in text and "\r" not in text, "line must be a single line"
    assert text.strip(), "line must not be only whitespace"
    assert text.startswith("$"), "line must open with the exact price"
    assert text.count(":") == 1, "line must carry exactly one reason"


def main() -> None:
    text = LINE
    # A fixed constant: every run writes byte-identical output.
    validate(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
