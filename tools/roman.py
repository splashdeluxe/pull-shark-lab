#!/usr/bin/env python3
"""Convert between integers and Roman numerals, both directions.

Usage:
    python3 roman.py 2026
    python3 roman.py MMXXVI

Covers 1-3999, the standard subtractive notation (IV, IX, XL, XC, CD, CM).
from_roman rejects non-canonical forms like IIII or VV.
"""

import re

_TABLE = [
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"),
    (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"),
    (5, "V"), (4, "IV"), (1, "I"),
]
_CANONICAL = re.compile(r"^M{0,3}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})$")
_VALUES = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def to_roman(n: int) -> str:
    if not 1 <= n <= 3999:
        raise ValueError("only 1-3999 can be written in standard Roman numerals")
    out = []
    for value, symbol in _TABLE:
        while n >= value:
            out.append(symbol)
            n -= value
    return "".join(out)


def from_roman(text: str) -> int:
    cleaned = text.strip().upper()
    if not cleaned or not _CANONICAL.match(cleaned):
        raise ValueError(f"not a canonical Roman numeral: {text!r}")
    total, previous = 0, 0
    for ch in reversed(cleaned):
        value = _VALUES[ch]
        total += -value if value < previous else value
        previous = max(previous, value)
    return total


def main() -> int:
    import sys
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    arg = sys.argv[1]
    print(from_roman(arg) if arg.isalpha() else to_roman(int(arg)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
