#!/usr/bin/env python3
"""Extract the links from a Markdown document, ignoring code fences.

Usage:
    python3 markdown_link_extract.py README.md

Prints one line per link: text, URL, and whether it is an image.
"""

import re

_LINK = re.compile(r"(!?)\[([^\]]*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")


def extract_links(markdown: str) -> list:
    links, in_fence = [], False
    for line in markdown.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for bang, text, url in _LINK.findall(line):
            links.append({"text": text, "url": url, "image": bang == "!"})
    return links


def main() -> int:
    import sys
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    with open(sys.argv[1], encoding="utf-8") as fh:
        for link in extract_links(fh.read()):
            print(f"{'image' if link['image'] else 'link'}: [{link['text'] or ' ' }]({link['url']})".replace("] ", "]"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
