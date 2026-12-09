#!/usr/bin/env python3
"""Validate JSON files and report the first error with its position.

Usage:
    python3 json_check.py file1.json [file2.json ...]

Exit code is 0 when every file parses, 1 otherwise. Built for checking
config and feed files before a commit, where a trailing comma in a
200-line shortlist feed is otherwise a silent break.
"""

import json
import sys


def check(path: str) -> str | None:
    """Return an error description, or None when the file parses."""
    try:
        with open(path, encoding="utf-8") as fh:
            json.load(fh)
    except json.JSONDecodeError as e:
        return f"{path}: line {e.lineno}, column {e.colno}: {e.msg}"
    except OSError as e:
        return f"{path}: {e.strerror or e}"
    return None


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    bad = 0
    for path in sys.argv[1:]:
        err = check(path)
        if err:
            print(err)
            bad += 1
        else:
            print(f"{path}: OK")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
