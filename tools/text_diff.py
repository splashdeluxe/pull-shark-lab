#!/usr/bin/env python3
"""Diff two text files and report a similarity score.

Usage:
    python3 text_diff.py old.md new.md

Prints the unified diff, then a summary line: lines added, lines removed,
and the difflib similarity ratio of the two texts.
"""

import difflib


def diff_lines(a: str, b: str, a_name: str = "a", b_name: str = "b") -> list:
    return list(difflib.unified_diff(
        a.splitlines(), b.splitlines(), fromfile=a_name, tofile=b_name, lineterm=""))


def summarise(a: str, b: str) -> dict:
    diff = diff_lines(a, b)
    added = sum(1 for line in diff if line.startswith("+") and not line.startswith("+++"))
    removed = sum(1 for line in diff if line.startswith("-") and not line.startswith("---"))
    ratio = difflib.SequenceMatcher(None, a, b).ratio()
    return {"added": added, "removed": removed, "similarity": round(ratio, 4)}


def main() -> int:
    import sys
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    with open(sys.argv[1], encoding="utf-8") as fh:
        a = fh.read()
    with open(sys.argv[2], encoding="utf-8") as fh:
        b = fh.read()
    print("\n".join(diff_lines(a, b, sys.argv[1], sys.argv[2])))
    print(summarise(a, b))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
