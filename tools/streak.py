#!/usr/bin/env python3
"""Compute current and longest daily streaks from a list of ISO dates.

Usage:
    python3 streak.py 2026-12-01 2026-12-02 2026-12-03
    printf '2026-12-01\n2026-12-02\n' | python3 streak.py -

Duplicates and out-of-order dates are fine. A streak is a run of
consecutive calendar days. The current streak counts back from the
latest date present, not from today, so the tool stays testable.
"""

import sys
from datetime import date, timedelta


def parse_dates(values: list[str]) -> list[date]:
    return sorted({date.fromisoformat(v.strip()) for v in values if v.strip()})


def streaks(days: list[date]) -> tuple[int, int]:
    """Return (longest, current) streak lengths for sorted unique days."""
    if not days:
        return 0, 0
    longest = current = 1
    for prev, day in zip(days, days[1:]):
        if day - prev == timedelta(days=1):
            current += 1
        else:
            current = 1
        longest = max(longest, current)
    return longest, current


def main() -> int:
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return 2
    if args == ["-"]:
        values = sys.stdin.read().split()
    else:
        values = args
    days = parse_dates(values)
    longest, current = streaks(days)
    print(f"{len(days)} active days, longest streak {longest}, current streak {current}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
