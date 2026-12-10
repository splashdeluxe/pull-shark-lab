#!/usr/bin/env python3
"""Luhn checksum for card and ID numbers: validate, or complete a partial.

Usage:
    python3 luhn_check.py 4242424242424242
    python3 luhn_check.py --complete 424242424242424

The test card number above is the industry-standard dummy. This checks
the checksum only; it says nothing about whether a number is real.
"""


def _digits(number: str) -> list:
    cleaned = "".join(number.split()).replace("-", "")
    if not cleaned.isdigit() or len(cleaned) < 2:
        raise ValueError("expected at least two digits")
    return [int(ch) for ch in cleaned]


def _luhn_sum(digits: list) -> int:
    total = 0
    for i, digit in enumerate(reversed(digits)):
        if i % 2 == 1:
            digit *= 2
            if digit > 9:
                digit -= 9
        total += digit
    return total


def luhn_valid(number: str) -> bool:
    return _luhn_sum(_digits(number)) % 10 == 0


def check_digit(partial: str) -> int:
    digits = _digits(partial + "0")
    return (10 - _luhn_sum(digits) % 10) % 10


def main() -> int:
    import sys
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    if sys.argv[1] == "--complete":
        partial = sys.argv[2]
        print(partial + str(check_digit(partial)))
    else:
        print("valid" if luhn_valid(sys.argv[1]) else "invalid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
