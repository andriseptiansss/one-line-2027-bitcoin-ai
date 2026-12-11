#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes one honest, checkable prediction to /output/entry.txt (and prints it).
"""

import os

LINE = (
    "By December 2027, Bitcoin will trade above $150,000 while at least "
    "one AI agent closes a real software contract without a human in the loop."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
assert 1 <= len(LINE) <= 200, f"entry must be 1-200 characters, got {len(LINE)}"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
