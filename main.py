#!/usr/bin/env python3
"""Write one one-sentence Moon restaurant review to /output/entry.txt.

Entry for the make.fun bounty "One-Sentence Moon Restaurant Review"
($2, https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba),
by @piratedyan-02.

The sentence is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief in order: it really is a review of
the Moon as a restaurant (cheese course is the landscape, Earthrise from the
window seat), with a verdict (four stars), a complaint (the wine list), a
recommendation (book the window seat), the atmosphere (Earthrise), and the
bill ($0, waiter floated off). One breath, punch on the last words.
"""

import os
from pathlib import Path

LINE = (
    "Four stars: the cheese course is literally the landscape, the wine list "
    "is one dusty bottle from 1969, and the bill is $0 because the waiter "
    "floated off before bringing it \u2014 but book the window seat, "
    "Earthrise is worth the 384,400 km."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
