#!/usr/bin/env python3
"""Print a table of contents for a Markdown file.

Usage:
    python3 markdown_toc.py README.md [--max-depth 3]

Headings inside fenced code blocks are ignored. Anchors follow the
GitHub slug rule: lowercase, spaces to hyphens, punctuation dropped.
"""

import re
import sys

HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")


def slugify(text: str) -> str:
    text = text.strip().lower()
    text = re.sub(r"[^a-z0-9\s-]", "", text)
    return re.sub(r"\s", "-", text)


def toc(markdown: str, max_depth: int = 3) -> list[str]:
    lines: list[str] = []
    in_fence = False
    for raw in markdown.splitlines():
        if raw.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = HEADING.match(raw)
        if not m:
            continue
        depth = len(m.group(1))
        if depth > max_depth:
            continue
        title = m.group(2)
        indent = "  " * (depth - 1)
        lines.append(f"{indent}- [{title}](#{slugify(title)})")
    return lines


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    max_depth = 3
    for a in sys.argv[1:]:
        if a.startswith("--max-depth"):
            max_depth = int(a.split("=")[-1]) if "=" in a else 3
    if not args:
        print(__doc__)
        return 2
    with open(args[0], encoding="utf-8") as fh:
        print("\n".join(toc(fh.read(), max_depth)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
