#!/usr/bin/env python3
"""Remove duplicate rows from a CSV file, keeping the first occurrence.

Usage:
    python3 csv_dedupe.py input.csv --key company --out clean.csv

Without --out, the result goes to stdout. Without --key, whole rows are
compared. Built for cleaning job-tracker exports, where the same role
often lands twice from two sourcing runs.
"""

import argparse
import csv
import sys


def dedupe(rows: list[dict], key: str | None) -> list[dict]:
    seen: set = set()
    out: list[dict] = []
    for row in rows:
        marker = row.get(key, "") if key else tuple(row.values())
        if marker in seen:
            continue
        seen.add(marker)
        out.append(row)
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input")
    ap.add_argument("--key", default=None, help="column name to dedupe on")
    ap.add_argument("--out", default=None, help="output file (default: stdout)")
    args = ap.parse_args()

    with open(args.input, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        rows = list(reader)
        fields = reader.fieldnames
    if args.key and fields and args.key not in fields:
        print(f"error: no column named {args.key!r}; columns are {fields}", file=sys.stderr)
        return 2

    kept = dedupe(rows, args.key)
    dest = open(args.out, "w", newline="", encoding="utf-8") if args.out else sys.stdout
    try:
        writer = csv.DictWriter(dest, fieldnames=fields)
        writer.writeheader()
        writer.writerows(kept)
    finally:
        if args.out:
            dest.close()
    print(f"kept {len(kept)} of {len(rows)} rows", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
