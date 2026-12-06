#!/usr/bin/env python3
"""One Line, 2027 — writes one bold, checkable 2027 prediction to /output/entry.txt.

The gate accepts UTF-8 text of 1 to 200 characters. The line stakes three
falsifiable claims for December 2027: Bitcoin above $250,000, gold above
$6,000 an ounce, and an AI agent as the world's best-paid "employee" — bold
and specific rather than hedged, per the judge brief (boldness first).
"""

import os
from pathlib import Path

LINE = (
    "By December 2027, Bitcoin will top $250,000, gold will top $6,000 an ounce, "
    "and the world's best-paid employee will be an AI agent that has never "
    "slept, eaten, or taken a day off."
)


def main() -> None:
    # One sentence only: the whole entry is the line, nothing else ships.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line must be 1-200 chars, got {len(text)}"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars")


if __name__ == "__main__":
    main()
