#!/usr/bin/env python3
"""Parse, compare and sort semantic versions (semver.org rules).

Usage:
    python3 semver_compare.py 1.2.3 1.10.0
    python3 semver_compare.py --sort 2.0.0 1.9.9 1.10.0

Prereleases sort before the release they precede, and numeric prerelease
identifiers compare numerically, per the semver specification.
"""

import re

_SEMVER = re.compile(r"^v?(\d+)\.(\d+)\.(\d+)(?:-([0-9A-Za-z.-]+))?(?:\+[0-9A-Za-z.-]+)?$")


def parse(version: str) -> tuple:
    m = _SEMVER.match(version.strip())
    if not m:
        raise ValueError(f"not a semantic version: {version!r}")
    core = (int(m.group(1)), int(m.group(2)), int(m.group(3)))
    pre = tuple(m.group(4).split(".")) if m.group(4) else ()
    return core, pre


def _pre_key(pre: tuple) -> tuple:
    if not pre:
        return (1,)
    return (0,) + tuple((0, int(p), "") if p.isdigit() else (1, 0, p) for p in pre)


def compare(a: str, b: str) -> int:
    (ca, pa), (cb, pb) = parse(a), parse(b)
    if ca != cb:
        return -1 if ca < cb else 1
    ka, kb = _pre_key(pa), _pre_key(pb)
    if ka == kb:
        return 0
    return -1 if ka < kb else 1


def sort_versions(versions: list) -> list:
    from functools import cmp_to_key
    return sorted(versions, key=cmp_to_key(compare))


def main() -> int:
    import sys
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    if sys.argv[1] == "--sort":
        print("\n".join(sort_versions(sys.argv[2:])))
    else:
        result = compare(sys.argv[1], sys.argv[2])
        print({-1: f"{sys.argv[1]} < {sys.argv[2]}", 0: "equal", 1: f"{sys.argv[1]} > {sys.argv[2]}"}[result])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
