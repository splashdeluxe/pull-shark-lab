"""Convert a CSV file to JSON.

Usage:
    python tools/csv_to_json.py data.csv
    python tools/csv_to_json.py data.csv > data.json
"""

import csv
import json
import sys
from pathlib import Path


def convert(path):
    """Read a CSV file and return its rows as a list of dicts."""
    with Path(path).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def main(argv):
    if len(argv) != 2:
        print("Usage: python tools/csv_to_json.py <file.csv>")
        return 2
    try:
        rows = convert(argv[1])
    except FileNotFoundError:
        print(f"File not found: {argv[1]}")
        return 1
    print(json.dumps(rows, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
