"""Estimate reading time for a file or a piece of text.

Usage:
    python tools/reading_time.py README.md
    python tools/reading_time.py "a short piece of text"
"""

import math
import sys
from pathlib import Path

DEFAULT_WPM = 200


def estimate(text, wpm=DEFAULT_WPM):
    """Return (word_count, minutes) for text at the given reading speed."""
    words = len(text.split())
    minutes = math.ceil(words / wpm) if words else 0
    return words, minutes


def main(argv):
    if len(argv) < 2:
        print("Usage: python tools/reading_time.py <file or text>")
        return 2
    source = argv[1]
    path = Path(source)
    text = path.read_text(encoding="utf-8") if path.is_file() else source
    words, minutes = estimate(text)
    if minutes == 1:
        print(f"{words} words, about 1 minute to read")
    else:
        print(f"{words} words, about {minutes} minutes to read")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
