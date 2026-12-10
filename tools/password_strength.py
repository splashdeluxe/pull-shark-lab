#!/usr/bin/env python3
"""Score a password's strength from its shape, with concrete feedback.

Usage:
    python3 password_strength.py 'correct horse battery staple'

A local shape check only: length, character classes, repeats and simple
sequences. It never sends the password anywhere, and a good score is not
a promise: uniqueness per site matters more than any score.
"""

import re


def score(password: str) -> tuple:
    points, feedback = 0, []
    if len(password) >= 8:
        points += 1
    else:
        feedback.append("use at least 8 characters")
    if len(password) >= 14:
        points += 1
    else:
        feedback.append("longer is stronger: 14+ characters earns a point")
    classes = sum(bool(re.search(p, password)) for p in (r"[a-z]", r"[A-Z]", r"\d", r"[^A-Za-z0-9]"))
    if classes >= 3:
        points += 1
    else:
        feedback.append("mix upper, lower, digits and symbols")
    if classes == 4:
        points += 1
    if re.search(r"(.)\1\1", password):
        points = max(0, points - 1)
        feedback.append("avoid three or more repeated characters")
    if re.search(r"(012|123|234|345|456|567|678|789|abc|bcd|cde|def)", password.lower()):
        points = max(0, points - 1)
        feedback.append("avoid simple sequences like 123 or abc")
    return min(points, 4), feedback


def main() -> int:
    import sys
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    value, feedback = score(sys.argv[1])
    print(f"score: {value}/4")
    for line in feedback:
        print(f"- {line}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
