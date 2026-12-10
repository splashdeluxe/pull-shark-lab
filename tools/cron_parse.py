#!/usr/bin/env python3
"""Next run time for a standard five-field cron expression.

Usage:
    python3 cron_parse.py "0 9 * * 1" [from-iso-datetime]

Supports *, lists (1,15), ranges (1-5) and steps (*/15) in each field.
Day-of-week uses cron numbering: 0 and 7 are Sunday.
"""

from datetime import datetime, timedelta


def _field(spec: str, low: int, high: int) -> set:
    values = set()
    for part in spec.split(","):
        step = 1
        if "/" in part:
            part, step_text = part.split("/", 1)
            step = int(step_text)
        if part == "*":
            start, end = low, high
        elif "-" in part:
            start, end = (int(x) for x in part.split("-", 1))
        else:
            start = end = int(part)
        values.update(range(start, end + 1, step))
    return values


def parse(expr: str) -> tuple:
    fields = expr.split()
    if len(fields) != 5:
        raise ValueError("expected five fields: minute hour day-of-month month day-of-week")
    minute, hour, dom, month, dow = fields
    return (
        _field(minute, 0, 59), _field(hour, 0, 23), _field(dom, 1, 31),
        _field(month, 1, 12), {d % 7 for d in _field(dow, 0, 7)},
    )


def next_run(expr: str, after: datetime) -> datetime:
    minutes, hours, doms, months, dows = parse(expr)
    current = after.replace(second=0, microsecond=0) + timedelta(minutes=1)
    deadline = current + timedelta(days=366 * 4)
    while current <= deadline:
        cron_dow = (current.weekday() + 1) % 7
        if (current.minute in minutes and current.hour in hours
                and current.day in doms and current.month in months
                and cron_dow in dows):
            return current
        current += timedelta(minutes=1)
    raise ValueError("no run found within four years")


def main() -> int:
    import sys
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    start = datetime.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else datetime.now()
    print(next_run(sys.argv[1], start).isoformat())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
