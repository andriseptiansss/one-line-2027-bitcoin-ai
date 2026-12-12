#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Revised: dropped the tidy two-part forecast, kept it checkable
(a closing price, a $50 payment) and let it sound like a guess
typed late, not a pitch. Writes the line to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
Gate from RULES.txt: UTF-8 text, 1 to 200 characters.
"""

import os
from pathlib import Path

LINE = (
    "end of 2027, i reckon bitcoin closes under $120k. the ai bit's "
    "the weird one, some agent will have paid a human $50 on fiverr "
    "to click a captcha for it."
)

MIN_LEN = 1
MAX_LEN = 200


def main() -> None:
    if not MIN_LEN <= len(LINE) <= MAX_LEN or not LINE.strip():
        raise ValueError(f"entry must be {MIN_LEN}-{MAX_LEN} chars, got {len(LINE)}")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
