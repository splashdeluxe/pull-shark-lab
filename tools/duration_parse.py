#!/usr/bin/env python3
"""Parse human durations ("1h30m", "2d 4h", "90s") into seconds and back.

Usage:
    python3 duration_parse.py "1h30m"
    python3 duration_parse.py --format 5400
"""

import re

_UNITS = {"d": 86400, "h": 3600, "m": 60, "s": 1}
_TOKEN = re.compile(r"(\d+(?:\.\d+)?)\s*([dhms])")


def parse_duration(text: str) -> float:
    cleaned = text.strip().lower()
    if not cleaned:
        raise ValueError("empty duration")
    total, pos = 0.0, 0
    for match in _TOKEN.finditer(cleaned):
        if cleaned[pos:match.start()].strip():
            raise ValueError(f"cannot parse duration: {text!r}")
        total += float(match.group(1)) * _UNITS[match.group(2)]
        pos = match.end()
    if pos == 0 or cleaned[pos:].strip():
        raise ValueError(f"cannot parse duration: {text!r}")
    return total


def format_duration(seconds: float) -> str:
    seconds = int(round(seconds))
    if seconds == 0:
        return "0s"
    parts = []
    for unit, size in (("d", 86400), ("h", 3600), ("m", 60), ("s", 1)):
        qty, seconds = divmod(seconds, size)
        if qty:
            parts.append(f"{qty}{unit}")
    return "".join(parts)


def main() -> int:
    import sys
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    if sys.argv[1] == "--format":
        print(format_duration(float(sys.argv[2])))
    else:
        print(int(parse_duration(sys.argv[1])))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
