#!/usr/bin/env python3
"""Convert between Unix epoch seconds and ISO 8601 UTC timestamps.

Usage:
    python3 epoch_convert.py 1796889600
    python3 epoch_convert.py "2026-12-10T02:24:00Z"
"""

from datetime import datetime, timezone


def from_epoch(seconds: float) -> str:
    return datetime.fromtimestamp(seconds, tz=timezone.utc).isoformat()


def to_epoch(text: str) -> float:
    cleaned = text.strip()
    if cleaned.endswith("Z"):
        cleaned = cleaned[:-1] + "+00:00"
    moment = datetime.fromisoformat(cleaned)
    if moment.tzinfo is None:
        moment = moment.replace(tzinfo=timezone.utc)
    return moment.timestamp()


def main() -> int:
    import sys
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    arg = sys.argv[1]
    print(int(to_epoch(arg)) if ("T" in arg or "-" in arg) else from_epoch(float(arg)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
