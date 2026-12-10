#!/usr/bin/env python3
"""Most frequent words in a text, with an optional stopword filter.

Usage:
    python3 word_freq.py draft.md [count]

Counts case-insensitively and splits on non-word characters, so Markdown
markup and punctuation do not become "words".
"""

import re
from collections import Counter

STOPWORDS = {
    "the", "a", "an", "and", "or", "of", "to", "in", "is", "are", "was",
    "for", "on", "with", "as", "by", "at", "it", "this", "that", "be",
}


def top_words(text: str, n: int = 10, drop_stopwords: bool = True) -> list:
    words = re.findall(r"[a-z0-9']+", text.lower())
    if drop_stopwords:
        words = [w for w in words if w not in STOPWORDS]
    return Counter(words).most_common(n)


def main() -> int:
    import sys
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    with open(sys.argv[1], encoding="utf-8") as fh:
        text = fh.read()
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    for word, count in top_words(text, n):
        print(f"{count:>5}  {word}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
