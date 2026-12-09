#!/usr/bin/env python3
"""List a GitHub user's repositories with their star counts.

Usage:
    python3 star_tracker.py [username]

Prints each public repository with its stars, sorted by stars, plus the
total. Uses the GITHUB_TOKEN environment variable when set; works
unauthenticated for light use. Built for tracking Starstruck progress,
where one repository needs 16 stars for the first tier.
"""

import json
import os
import sys
import urllib.request


def fetch_repos(user: str) -> list[dict]:
    url = f"https://api.github.com/users/{user}/repos?per_page=100&sort=updated"
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "pull-shark-lab-star-tracker",
        },
    )
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read())


def main() -> int:
    user = sys.argv[1] if len(sys.argv) > 1 else "splashdeluxe"
    repos = fetch_repos(user)
    total = 0
    for repo in sorted(repos, key=lambda r: -r["stargazers_count"]):
        total += repo["stargazers_count"]
        print(f"{repo['stargazers_count']:>5}  {repo['full_name']}")
    print(f"total: {total} stars across {len(repos)} repos")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
