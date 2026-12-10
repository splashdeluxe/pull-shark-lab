#!/usr/bin/env python3
"""Validate a UUID string and report its version and canonical form.

Usage:
    python3 uuid_check.py 550e8400-e29b-41d4-a716-446655440000
"""

import uuid


def inspect(value: str) -> dict | None:
    try:
        parsed = uuid.UUID(value.strip())
    except (ValueError, AttributeError, TypeError):
        return None
    return {
        "canonical": str(parsed),
        "version": parsed.version,
        "variant": str(parsed.variant),
        "is_nil": parsed.int == 0,
    }


def is_uuid(value: str) -> bool:
    return inspect(value) is not None


def main() -> int:
    import sys
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    info = inspect(sys.argv[1])
    print(info if info else "not a UUID")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
