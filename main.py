#!/usr/bin/env python3
"""Write one funny alarm-clock review to entry.txt.

Candidates considered while writing this entry (all original, one line):
- Its bedside glow says "stay", its 6:30 shriek says "run", and snooze
  rents me nine minutes between betrayals.
- The snooze button is a nine-minute subscription to being screamed at
  by a glowing bedside gremlin at 6:30.
- Its 6:30 shriek holds me hostage, its glow acts innocent, and snooze
  is a negotiator who only offers nine minutes.
- Five stars: the bedside glow whispers, the 6:30 shriek screams, and
  snooze sells me nine-minute ceasefires.

The chosen line keeps the review voice ("Five stars"), names all three
specifics of this clock (bedside glow, 6:30 shriek, snooze button), and
lands its twist last: snooze as a ceasefire the reviewer keeps renewing.
"""

import os
from pathlib import Path

REVIEW = (
    "Five stars — bedside glow: spa; 6:30 shriek: exorcism; "
    "snooze button: a nine-minute ceasefire I keep renewing."
)

SPECIFICS = ("bedside glow", "6:30 shriek", "snooze button")
MAX_CHARACTERS = 140


def validate(review: str) -> str:
    """Return the review unchanged, or raise if it breaks the gate."""
    if not isinstance(review, str):
        raise TypeError("review must be text")
    if "\n" in review or "\r" in review:
        raise ValueError("review must be a single line")
    if not review.strip():
        raise ValueError("review must not be only whitespace")
    if len(review) > MAX_CHARACTERS:
        raise ValueError(f"review is {len(review)} characters, over 140")
    if review.encode("utf-8").decode("utf-8") != review:
        raise ValueError("review must round-trip as UTF-8 text")
    lowered = review.lower()
    missing = [term for term in SPECIFICS if term not in lowered]
    if missing:
        raise ValueError(f"review misses clock specifics: {missing}")
    if not lowered.startswith("five stars"):
        raise ValueError("review must open as a review, not a morning joke")
    return review


def output_path() -> Path:
    """The harness sets MAKEFUN_OUTPUT_DIR; production uses /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    review = validate(REVIEW)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(review + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
