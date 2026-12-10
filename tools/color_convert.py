#!/usr/bin/env python3
"""Convert colours between hex, RGB and HSL.

Usage:
    python3 color_convert.py "#45bd62"
    python3 color_convert.py 69 189 98
"""

import colorsys


def hex_to_rgb(value: str) -> tuple:
    text = value.strip().lstrip("#")
    if len(text) == 3:
        text = "".join(ch * 2 for ch in text)
    if len(text) != 6:
        raise ValueError(f"not a hex colour: {value!r}")
    return tuple(int(text[i:i + 2], 16) for i in (0, 2, 4))


def rgb_to_hex(r: int, g: int, b: int) -> str:
    for channel in (r, g, b):
        if not 0 <= channel <= 255:
            raise ValueError("channel outside 0-255")
    return f"#{r:02x}{g:02x}{b:02x}"


def rgb_to_hsl(r: int, g: int, b: int) -> tuple:
    h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    return round(h * 360), round(s * 100), round(l * 100)


def hsl_to_rgb(h: float, s: float, l: float) -> tuple:
    r, g, b = colorsys.hls_to_rgb((h % 360) / 360, l / 100, s / 100)
    return round(r * 255), round(g * 255), round(b * 255)


def main() -> int:
    import sys
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    if sys.argv[1].startswith("#") or len(sys.argv) == 2:
        r, g, b = hex_to_rgb(sys.argv[1])
        print(f"rgb({r}, {g}, {b})  hsl{rgb_to_hsl(r, g, b)}")
    else:
        print(rgb_to_hex(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
