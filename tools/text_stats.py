#!/usr/bin/env python3
"""Word, sentence and reading-time stats for a text or Markdown file.

Usage:
    python3 text_stats.py draft.md

Markdown syntax characters are stripped before counting, so the numbers
describe the prose, not the markup. Reading time assumes 200 words per
minute. Built for checking draft lengths against a target before sending.
"""

import re
import sys

WORDS_PER_MINUTE = 200


def clean(markdown: str) -> str:
    text = re.sub(r"```.*?```", " ", markdown, flags=re.S)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"[#>*`_~|-]", " ", text)
    return text


def stats(text: str) -> dict:
    words = clean(text).split()
    sentences = [s for s in re.split(r"[.!?]+", clean(text)) if s.strip()]
    return {
        "words": len(words),
        "sentences": len(sentences),
        "reading_minutes": round(len(words) / WORDS_PER_MINUTE, 1),
    }


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    with open(sys.argv[1], encoding="utf-8") as fh:
        result = stats(fh.read())
    print(
        f"{result['words']} words, {result['sentences']} sentences, "
        f"about {result['reading_minutes']} min to read"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
