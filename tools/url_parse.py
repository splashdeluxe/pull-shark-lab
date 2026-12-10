#!/usr/bin/env python3
"""Break a URL into its parts, and build query strings back up.

Usage:
    python3 url_parse.py "https://example.com:8443/jobs?q=pm&loc=berlin"
"""

from urllib.parse import parse_qsl, urlencode, urlsplit


def parse(url: str) -> dict:
    parts = urlsplit(url)
    return {
        "scheme": parts.scheme,
        "host": parts.hostname,
        "port": parts.port,
        "path": parts.path,
        "query": dict(parse_qsl(parts.query, keep_blank_values=True)),
        "fragment": parts.fragment,
    }


def build_query(params: dict) -> str:
    return urlencode(params, doseq=True)


def main() -> int:
    import sys
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    import json
    print(json.dumps(parse(sys.argv[1]), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
