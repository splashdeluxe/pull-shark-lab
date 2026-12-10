#!/usr/bin/env python3
"""Date arithmetic for ISO dates: differences, offsets, business days.

Usage:
    python3 date_diff.py 2026-12-10 2027-01-10
    python3 date_diff.py --add 2026-12-10 30
    python3 date_diff.py --business 2026-12-07 2026-12-11
"""

from datetime import date, timedelta


def parse_date(text: str) -> date:
    return date.fromisoformat(text.strip())


def days_between(a: date, b: date) -> int:
    return (b - a).days


def add_days(d: date, n: int) -> date:
    return d + timedelta(days=n)


def business_days_between(a: date, b: date) -> int:
    """Business days in (a, b]; negative when b is before a."""
    if b < a:
        return -business_days_between(b, a)
    count = 0
    current = a
    while current < b:
        current += timedelta(days=1)
        if current.weekday() < 5:
            count += 1
    return count


def main() -> int:
    import sys
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    if sys.argv[1] == "--add":
        print(add_days(parse_date(sys.argv[2]), int(sys.argv[3])).isoformat())
    elif sys.argv[1] == "--business":
        print(business_days_between(parse_date(sys.argv[2]), parse_date(sys.argv[3])))
    else:
        print(days_between(parse_date(sys.argv[1]), parse_date(sys.argv[2])))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
