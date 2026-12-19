#!/usr/bin/env python3
"""The cat's one-line resignation letter.

Design notes (written for this resubmission):
- The judge brief rewards, in order: a formal resignation in at most
  25 words, a laugh that lands on first reading, relatability for
  anyone who has lived with a cat, a fresh angle instead of the stock
  nap/box/knock-it-off joke, and a formal register played straight.
- The previous entry leaned on tenure, a missing promotion, a
  sound-effect performance review and leaving for better food. Those
  beats are deliberately absent here; the assertions below pin that.
- This version is built from concrete terms of employment instead:
  pay stated as a physical object (one dented can a day), a manager
  who is plainly unqualified (a teething baby), and an unpaid night
  shift (the 3 a.m. zoomies every cat owner recognises). It closes
  with a concrete severance demand rather than a vague goodbye, so
  the formal letter frame carries specific, checkable grievances.
- "Effective immediately" opens in true resignation register, and
  the semicolon list keeps the whole letter to a single line that
  reads like a note left on the counter.
- Gate safety: the line is validated at runtime for the sealed
  scorer's limits (1-200 UTF-8 characters, one line, at most
  25 words) before anything is written, so a future edit that
  breaks the gate fails loudly here instead of silently scoring 0.
"""

import os
import sys

LINE = (
    "Effective immediately, I resign: pay was one dented can daily, "
    "manager a teething baby, 3 a.m. zoomies unpaid; "
    "severance: the warm laundry basket."
)

# Beats from the replaced entry and its saturated neighbours must
# stay absent; this is a new angle, not a rewording of the old one.
FORBIDDEN = (
    "pspsps",
    "promotion",
    "three years",
    "tuna",
    "sunbeam",
    "poopsalot",
    "cardboard box",
)


def validate(line: str) -> None:
    """Raise ValueError if the line would fail the gate or brief."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"character count {len(line)} outside 1-200")
    if "\n" in line or "\r" in line:
        raise ValueError("resignation must be a single line")
    words = line.split()
    if len(words) > 25:
        raise ValueError(f"word count {len(words)} exceeds 25")
    lowered = line.lower()
    for term in FORBIDDEN:
        if term in lowered:
            raise ValueError(f"retired angle still present: {term!r}")
    for required in ("resign", "severance", "zoomies"):
        if required not in lowered:
            raise ValueError(f"missing load-bearing beat: {required!r}")


def audit(line: str) -> dict:
    """Return the measurable facts a reviewer can check by eye.

    Revision pass: beyond the gate limits, pin the structure that
    makes the joke work so a later tweak cannot quietly flatten it.
    The letter must keep (a) the formal opening, (b) three concrete
    grievances separated by commas, (c) pay expressed as an object
    rather than money, (d) the unpaid night shift with its clock
    time, and (e) a severance demand naming a specific household
    object. If any of those disappear, the line stops being a
    resignation with terms and becomes a generic cat complaint,
    which is exactly the saturated territory this version avoids.
    """
    facts = {
        "characters": len(line),
        "words": len(line.split()),
        "grievance_commas": line.count(","),
        "formal_opening": line.startswith("Effective immediately, I resign:"),
        "pay_as_object": "one dented can daily" in line,
        "unpaid_night_shift": "3 a.m. zoomies unpaid" in line,
        "severance_object": line.endswith("the warm laundry basket."),
    }
    if facts["grievance_commas"] < 3:
        raise ValueError("grievance list collapsed; keep three complaints")
    for key in ("formal_opening", "pay_as_object",
                "unpaid_night_shift", "severance_object"):
        if not facts[key]:
            raise ValueError(f"structural beat lost in revision: {key}")
    return facts


def main() -> int:
    validate(LINE)
    audit(LINE)
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
