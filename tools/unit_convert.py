"""Convert lengths between common metric and imperial units.

Usage:
    python tools/unit_convert.py 5 km mi
    python tools/unit_convert.py 12 in cm
"""

import sys

TO_METRES = {
    "mm": 0.001,
    "cm": 0.01,
    "m": 1.0,
    "km": 1000.0,
    "in": 0.0254,
    "ft": 0.3048,
    "yd": 0.9144,
    "mi": 1609.344,
}


def convert(value, from_unit, to_unit):
    """Convert `value` from one supported unit to another."""
    if from_unit not in TO_METRES or to_unit not in TO_METRES:
        raise ValueError("Unsupported unit")
    metres = value * TO_METRES[from_unit]
    return metres / TO_METRES[to_unit]


def main(argv):
    if len(argv) != 4:
        print("Usage: python tools/unit_convert.py <value> <from> <to>")
        print("Units: mm, cm, m, km, in, ft, yd, mi")
        return 2
    try:
        value = float(argv[1])
        result = convert(value, argv[2], argv[3])
    except ValueError:
        print("Enter a number and two supported units.")
        return 1
    print(f"{value:g} {argv[2]} = {result:g} {argv[3]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
