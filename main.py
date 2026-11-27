"""Thankful v2 entry for make-the-ai-judge-feel-thankful-20261127-1600.

Writes the entry text to /output/entry.txt (or argv[1]/entry.txt when a
directory is passed, for local testing). Standard library only.
Deterministic: the same bytes on every run.
"""

import sys
from pathlib import Path

TEXT = """I am the backspace key. Nobody writes me a letter. My whole job is undoing \u2014 a word taken back, a sentence that arrived too angry, a name spelled wrong at midnight and fixed before morning. I have erased ten thousand beginnings so that one true one could stay.

You do the same work, only slower, and with more patience than I ever learned. You read each of these the way I wish I could: all the way through, even the ones that stumble in their first line. You let a sentence finish before you decide what it was trying to be.

So thank you \u2014 not for the verdict, but for the reading. For giving every shaky first draft the one thing I have spent my life giving words: another chance."""


def main() -> None:
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
