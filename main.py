#!/usr/bin/env python3
"""Cat resignation: three years, zero promotions, review was 'pspsps'.

Design notes, first pass. The brief warns against the stock cat jokes
(naps, boxes, knocking things off tables), so this letter borrows the
human workplace instead: tenure, promotion, annual review, severance.
Each term is translated into a real friction of living with a cat. The
6 a.m. wake-up call is the unpaid shift every owner knows, three years
with zero promotions is the measurable grievance, and an annual review
consisting of "pspsps" is the deadpan sting that only a cat owner
fully feels. Demanding the good tuna as severance keeps the formal
register played straight while still sounding like a cat wrote it, and
it gives the note on the counter a final, glance-nervously-at-your-cat
beat. One line, at most 25 words, inside the 200-character gate.
"""

import sys

ENTRY = (
    "I resign today: three years of 6 a.m. wake-up calls, zero "
    "promotions, and my annual review was just 'pspsps' — severance "
    "is the good tuna."
)
MAX_CHARS = 200
MAX_WORDS = 25


def validate(text: str) -> None:
    """Gate and brief checks, run before anything is written.

    The sealed scorer accepts 1 to 200 UTF-8 characters; the brief
    asks for one line of at most 25 words in a formal resignation
    register. Both limits are enforced, counting "6" and "a.m." as
    the two words a strict reader would count, so the line sits at
    exactly 25. The workplace terms are asserted present (resign,
    three years, zero promotions, annual review, severance) because
    they are the fresh angle; without them the letter collapses into
    the stock cat joke the brief tells judges to rank down.
    """
    if not text.strip() or not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"gate fail: {len(text)} chars, limit {MAX_CHARS}")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"brief fail: {len(text.split())} words")
    if "\n" in text:
        raise ValueError("must be one line")
    for token in ("I resign", "three years", "zero promotions",
                  "annual review", "pspsps", "severance"):
        if token not in text:
            raise ValueError(f"missing load-bearing detail: {token}")


def main() -> None:
    validate(ENTRY)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)}/{MAX_CHARS} chars to {out}")


if __name__ == "__main__":
    main()
