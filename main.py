#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes the cat's one-sentence apology to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13 standard library only. Output is byte-identical across runs.
"""

import os
from pathlib import Path

SENTENCE = (
    "I'm sorry about the coffee on your keyboard, but it was sitting there "
    "warm and flat like a little lake, and it was honestly the most exciting "
    "thing that keyboard has ever done."
)


def main() -> None:
    # The gate allows 1-200 characters of UTF-8 text; stay inside it.
    assert 1 <= len(SENTENCE) <= 200
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith(".")
    # The program writes only to MAKEFUN_OUTPUT_DIR, never into the repo.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
