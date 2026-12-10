#!/usr/bin/env python3
"""Flatten nested JSON into dot-path keys, and unflatten it back.

Usage:
    python3 json_flatten.py data.json
    python3 json_flatten.py --unflatten flat.json

Lists flatten with their index: {"a": [1, 2]} -> {"a.0": 1, "a.1": 2}.
"""

import json


def flatten(obj, sep: str = ".", prefix: str = "") -> dict:
    out = {}
    if isinstance(obj, dict):
        if not obj and prefix:
            out[prefix] = {}
        for key, value in obj.items():
            out.update(flatten(value, sep, f"{prefix}{sep}{key}" if prefix else str(key)))
    elif isinstance(obj, list):
        if not obj and prefix:
            out[prefix] = []
        for i, value in enumerate(obj):
            out.update(flatten(value, sep, f"{prefix}{sep}{i}" if prefix else str(i)))
    else:
        out[prefix] = obj
    return out


def unflatten(flat: dict, sep: str = ".") -> dict:
    root: dict = {}
    for path, value in flat.items():
        parts = path.split(sep)
        node = root
        for part in parts[:-1]:
            node = node.setdefault(part, {})
        node[parts[-1]] = value
    def restore(node):
        if isinstance(node, dict):
            if node and all(k.isdigit() for k in node):
                return [restore(node[str(i)]) for i in range(len(node))]
            return {k: restore(v) for k, v in node.items()}
        return node
    return restore(root)


def main() -> int:
    import sys
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    data = json.load(open(sys.argv[-1], encoding="utf-8"))
    result = unflatten(data) if "--unflatten" in sys.argv else flatten(data)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
