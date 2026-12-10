#!/usr/bin/env python3
"""Validate an IBAN with the ISO 13616 mod-97 check, and pretty-print it.

Usage:
    python3 iban_check.py DE89370400440532013000

Length is checked against the country table for the countries listed;
other countries fall back to the generic 15-34 character window. This
validates the number's shape and checksum, not that the account exists.
"""

_LENGTHS = {
    "DE": 22, "GB": 22, "FR": 27, "CH": 21, "NL": 18, "ES": 24,
    "IT": 27, "AT": 20, "BE": 16, "PL": 28, "IE": 22, "PT": 25,
}


def _mod97(iban: str) -> int:
    rearranged = iban[4:] + iban[:4]
    digits = ""
    for ch in rearranged:
        digits += str(int(ch, 36)) if not ch.isdigit() else ch
    remainder = 0
    for i in range(0, len(digits), 7):
        remainder = int(str(remainder) + digits[i:i + 7]) % 97
    return remainder


def validate_iban(raw: str) -> tuple:
    iban = "".join(raw.split()).upper()
    if len(iban) < 4 or not iban[:2].isalpha() or not iban[2:4].isdigit():
        return False, "does not start with a country code and check digits"
    if not iban.isalnum():
        return False, "contains characters other than letters and digits"
    expected = _LENGTHS.get(iban[:2])
    if expected is not None and len(iban) != expected:
        return False, f"length {len(iban)}, expected {expected} for {iban[:2]}"
    if not 15 <= len(iban) <= 34:
        return False, "length outside the IBAN window of 15-34"
    if _mod97(iban) != 1:
        return False, "mod-97 checksum fails"
    return True, "ok"


def format_iban(raw: str) -> str:
    iban = "".join(raw.split()).upper()
    return " ".join(iban[i:i + 4] for i in range(0, len(iban), 4))


def main() -> int:
    import sys
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    ok, reason = validate_iban(sys.argv[1])
    print(f"{format_iban(sys.argv[1])}: {'valid' if ok else 'invalid'} ({reason})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
