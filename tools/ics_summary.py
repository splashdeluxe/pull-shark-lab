#!/usr/bin/env python3
"""Summarise an .ics calendar file: one line per event.

Usage:
    python3 ics_summary.py calendar.ics

Prints DTSTART and SUMMARY for every VEVENT, sorted by start. Handles
folded lines (continuation lines starting with a space) and the common
DTSTART forms (date, UTC datetime, local datetime). No dependencies;
built for eyeballing an exported calendar before importing it elsewhere.
"""

import re
import sys


def unfold(text: str) -> list[str]:
    lines: list[str] = []
    for raw in text.replace("\r\n", "\n").split("\n"):
        if raw.startswith((" ", "\t")) and lines:
            lines[-1] += raw[1:]
        elif raw:
            lines.append(raw)
    return lines


def events(text: str) -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []
    current: dict[str, str] = {}
    in_event = False
    for line in unfold(text):
        if line == "BEGIN:VEVENT":
            in_event, current = True, {}
        elif line == "END:VEVENT":
            if current.get("DTSTART"):
                out.append((current["DTSTART"], current.get("SUMMARY", "(no summary)")))
            in_event = False
        elif in_event and ":" in line:
            key, _, value = line.partition(":")
            key = key.split(";")[0]
            if key in ("DTSTART", "SUMMARY"):
                current[key] = value.replace("\\,", ",").replace("\\n", " ")
    return sorted(out)


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    with open(sys.argv[1], encoding="utf-8") as fh:
        found = events(fh.read())
    for start, summary in found:
        print(f"{start}  {summary}")
    print(f"{len(found)} events")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
