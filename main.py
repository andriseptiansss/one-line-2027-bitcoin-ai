"""One line for 2027, bitcoin and AI edition. Gate: 200 characters max."""

import os
from pathlib import Path

TEXT = "end of 2027, i reckon bitcoin closes under $120k. the ai bit's the weird one, some agent will have paid a human $50 on fiverr to click a captcha for it."
MAX_CHARS = 200


def main() -> None:
    if len(TEXT) > MAX_CHARS:
        raise SystemExit(f"entry is {len(TEXT)} chars, gate allows {MAX_CHARS}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)
    print(f"({len(TEXT)} characters)")


if __name__ == "__main__":
    main()
