#!/usr/bin/env python3
"""Turn a title into a URL/filename slug, with a length cap and dedupe.

Usage:
    python3 slugify.py "My Great Post!" [existing-slug ...]

Prints a slug built from the title; if it collides with one of the extra
arguments, a -2, -3, ... suffix is appended until it is unique.
"""

import re
import unicodedata


def slugify(text: str, max_len: int = 80) -> str:
    ascii_text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_text.lower()).strip("-")
    if max_len > 0:
        slug = slug[:max_len].rstrip("-")
    return slug


def unique_slug(text: str, taken: set, max_len: int = 80) -> str:
    base = slugify(text, max_len) or "untitled"
    if base not in taken:
        return base
    n = 2
    while True:
        suffix = f"-{n}"
        candidate = slugify(text, max_len - len(suffix)) + suffix
        if candidate not in taken:
            return candidate
        n += 1


def main() -> int:
    import sys
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    print(unique_slug(sys.argv[1], set(sys.argv[2:])))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
