#!/usr/bin/env python3
"""Count merged pull requests for a GitHub user via the Search API.

Usage:
    python3 merged_pr_count.py [username]

Prints the total merged-PR count and the count merged today (UTC).
Uses the GITHUB_TOKEN environment variable when set (higher rate limits);
works unauthenticated for light use.

Built for tracking Pull Shark progress without opening a browser.
"""

import json
import os
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone


def search_count(query: str) -> int:
    url = "https://api.github.com/search/issues?" + urllib.parse.urlencode(
        {"q": query, "per_page": 1}
    )
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "pull-shark-lab-merged-pr-count",
        },
    )
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read())["total_count"]


def main() -> int:
    user = sys.argv[1] if len(sys.argv) > 1 else "splashdeluxe"
    total = search_count(f"type:pr is:merged author:{user}")
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    merged_today = search_count(f"type:pr is:merged author:{user} merged:{today}")
    print(f"{user}: {total} merged PRs total, {merged_today} merged today ({today} UTC)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
