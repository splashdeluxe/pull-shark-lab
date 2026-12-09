#!/usr/bin/env python3
"""Show progress toward the next GitHub achievement tier.

Usage:
    python3 achievement_progress.py <current> <tier1,tier2,...>

Example:
    python3 achievement_progress.py 42 2,16,128,1024
    -> 42: tier 16 reached, 86 to go to 128 (23.2% of the way)

Pure arithmetic, no network. Built for the daily Pull Shark check.
"""

import sys


def progress(current: int, tiers: list[int]) -> dict:
    """Return reached tier, next tier, remaining count and percent."""
    reached = 0
    for t in tiers:
        if current >= t:
            reached = t
        else:
            break
    nxt = next((t for t in tiers if t > current), None)
    if nxt is None:
        return {"reached": reached, "next": None, "remaining": 0, "percent": 100.0}
    prev = reached if reached else 0
    span = nxt - prev
    done = current - prev
    return {
        "reached": reached,
        "next": nxt,
        "remaining": nxt - current,
        "percent": round(100.0 * done / span, 1) if span else 100.0,
    }


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    current = int(sys.argv[1])
    tiers = [int(x) for x in sys.argv[2].split(",") if x]
    p = progress(current, tiers)
    if p["next"] is None:
        print(f"{current}: top tier reached ({p['reached']})")
    else:
        print(
            f"{current}: tier {p['reached']} reached, "
            f"{p['remaining']} to go to {p['next']} ({p['percent']}% of the way)"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
