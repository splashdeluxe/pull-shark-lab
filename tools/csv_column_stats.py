#!/usr/bin/env python3
"""Summary statistics for one numeric column of a CSV file.

Usage:
    python3 csv_column_stats.py jobs.csv salary_min

Prints count, missing, min, max, mean and median for the column. Cells that
do not parse as numbers are counted as non-numeric, never silently dropped.
"""

import csv
import statistics


def column_stats(rows: list, column: str) -> dict:
    values, missing, non_numeric = [], 0, 0
    for row in rows:
        cell = (row.get(column) or "").strip()
        if not cell:
            missing += 1
            continue
        try:
            values.append(float(cell.replace(",", "")))
        except ValueError:
            non_numeric += 1
    result = {"count": len(values), "missing": missing, "non_numeric": non_numeric}
    if values:
        result.update({
            "min": min(values), "max": max(values),
            "mean": round(statistics.fmean(values), 4),
            "median": statistics.median(values),
        })
    return result


def main() -> int:
    import sys
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    with open(sys.argv[1], newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    import json
    print(json.dumps(column_stats(rows, sys.argv[2]), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
