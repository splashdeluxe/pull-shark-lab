#!/usr/bin/env python3
"""Pragmatic email address validation: shape, not deliverability.

Usage:
    python3 email_check.py someone@example.com

Checks the rules that catch real typos: one @, no spaces, a dotted domain
with a plausible TLD, no leading/trailing/consecutive dots in either part.
It does not claim the mailbox exists.
"""

import re

_LOCAL = re.compile(r"^[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+$")
_LABEL = re.compile(r"^[A-Za-z0-9]([A-Za-z0-9-]*[A-Za-z0-9])?$")


def validate(address: str) -> tuple:
    address = address.strip()
    if not address:
        return False, "empty"
    if len(address) > 254:
        return False, "longer than 254 characters"
    if address.count("@") != 1:
        return False, "needs exactly one @"
    local, domain = address.split("@")
    if not local or len(local) > 64:
        return False, "local part missing or longer than 64 characters"
    if local.startswith(".") or local.endswith(".") or ".." in local:
        return False, "local part has leading, trailing or consecutive dots"
    if not _LOCAL.match(local):
        return False, "local part has characters outside the allowed set"
    labels = domain.split(".")
    if len(labels) < 2:
        return False, "domain has no dot"
    if any(not _LABEL.match(label) for label in labels):
        return False, "domain has an empty or invalid label"
    if len(labels[-1]) < 2 or not labels[-1].isalpha():
        return False, "top-level domain looks wrong"
    return True, "ok"


def main() -> int:
    import sys
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    ok, reason = validate(sys.argv[1])
    print(f"{sys.argv[1]}: {'valid' if ok else 'invalid'} ({reason})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
