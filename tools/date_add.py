"""Add or subtract days from a date.

Usage:
    python tools/date_add.py 2026-12-16 10
    python tools/date_add.py 2026-12-16 -7
"""

import sys
from datetime import date, timedelta


def add_days(value, days):
    """Return the date that is `days` after the ISO date `value`."""
    return date.fromisoformat(value) + timedelta(days=days)


def main(argv):
    if len(argv) != 3:
        print("Usage: python tools/date_add.py <YYYY-MM-DD> <days>")
        return 2
    try:
        days = int(argv[2])
        result = add_days(argv[1], days)
    except ValueError:
        print("Enter a valid date (YYYY-MM-DD) and a whole number of days.")
        return 1
    print(result.isoformat())
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
