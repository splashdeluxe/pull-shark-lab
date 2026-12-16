"""Validate ISBN-10 and ISBN-13 numbers.

Usage:
    python tools/isbn_check.py 978-3-16-148410-0
    python tools/isbn_check.py 0-306-40615-2 9783161484100
"""

import sys


def _clean(isbn):
    return isbn.replace("-", "").replace(" ", "").upper()


def _check_isbn10(cleaned):
    if len(cleaned) != 10 or not cleaned[:9].isdigit():
        return False
    if not (cleaned[9].isdigit() or cleaned[9] == "X"):
        return False
    total = 0
    for i, char in enumerate(cleaned):
        value = 10 if char == "X" else int(char)
        total += (10 - i) * value
    return total % 11 == 0


def _check_isbn13(cleaned):
    if len(cleaned) != 13 or not cleaned.isdigit():
        return False
    total = 0
    for i, char in enumerate(cleaned):
        weight = 1 if i % 2 == 0 else 3
        total += weight * int(char)
    return total % 10 == 0


def check(isbn):
    """Return (is_valid, label) for one ISBN string."""
    cleaned = _clean(isbn)
    if len(cleaned) == 10:
        if _check_isbn10(cleaned):
            return True, "valid ISBN-10"
        return False, "invalid ISBN-10 checksum"
    if len(cleaned) == 13:
        if _check_isbn13(cleaned):
            return True, "valid ISBN-13"
        return False, "invalid ISBN-13 checksum"
    return False, "not an ISBN-10 or ISBN-13"


def main(argv):
    if len(argv) < 2:
        print("Usage: python tools/isbn_check.py <isbn> [<isbn> ...]")
        return 2
    all_valid = True
    for value in argv[1:]:
        valid, label = check(value)
        all_valid = all_valid and valid
        print(f"{value}: {label}")
    return 0 if all_valid else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
