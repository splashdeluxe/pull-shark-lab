#!/usr/bin/env python3
"""Check a repository for the standard community and safety files.

Usage:
    python3 repo_health.py owner/repo

Reports which of README, LICENSE, CONTRIBUTING, SECURITY,
CODE_OF_CONDUCT, .gitignore and a CI workflow are present, by reading
the repository tree through the public API. Uses the GITHUB_TOKEN
environment variable when set.
"""

import json
import os
import sys
import urllib.request

EXPECTED = {
    "README": lambda paths: any(p.upper().startswith("README") for p in paths),
    "LICENSE": lambda paths: any(p.upper().startswith("LICENSE") for p in paths),
    "CONTRIBUTING": lambda paths: any(p.upper().startswith("CONTRIBUTING") for p in paths),
    "SECURITY": lambda paths: any(p.upper().startswith("SECURITY") for p in paths),
    "CODE_OF_CONDUCT": lambda paths: any(p.upper().startswith("CODE_OF_CONDUCT") for p in paths),
    ".gitignore": lambda paths: ".gitignore" in paths,
    "CI workflow": lambda paths: any(p.startswith(".github/workflows/") for p in paths),
}


def health(paths: list[str]) -> dict[str, bool]:
    return {name: check(paths) for name, check in EXPECTED.items()}


def fetch_paths(full_name: str) -> list[str]:
    url = f"https://api.github.com/repos/{full_name}/git/trees/HEAD?recursive=1"
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "pull-shark-lab-repo-health",
        },
    )
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        tree = json.loads(resp.read())["tree"]
    return [e["path"] for e in tree if e["type"] == "blob"]


def main() -> int:
    if len(sys.argv) != 2 or "/" not in sys.argv[1]:
        print(__doc__)
        return 2
    result = health(fetch_paths(sys.argv[1]))
    for name, present in result.items():
        print(f"{'ok  ' if present else 'MISS'} {name}")
    return 0 if all(result.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
