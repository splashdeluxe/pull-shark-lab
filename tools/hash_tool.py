#!/usr/bin/env python3
"""Hash text or a file with the common algorithms, or verify a digest.

Usage:
    python3 hash_tool.py "some text"
    python3 hash_tool.py --file path/to/file
    python3 hash_tool.py --check sha256 <digest> "some text"

Reads bytes exactly as given; files are hashed in chunks so large files
do not need to fit in memory.
"""

import hashlib

ALGORITHMS = ("md5", "sha1", "sha256", "sha512")
_CHUNK = 65536


def hash_bytes(data: bytes, algorithm: str = "sha256") -> str:
    return hashlib.new(algorithm, data).hexdigest()


def hash_file(path: str, algorithm: str = "sha256") -> str:
    digest = hashlib.new(algorithm)
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(_CHUNK), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify(data: bytes, algorithm: str, expected: str) -> bool:
    return hash_bytes(data, algorithm) == expected.strip().lower()


def main() -> int:
    import sys
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    if sys.argv[1] == "--file":
        for name in ALGORITHMS:
            print(f"{name}: {hash_file(sys.argv[2], name)}")
    elif sys.argv[1] == "--check":
        print("match" if verify(sys.argv[4].encode(), sys.argv[2], sys.argv[3]) else "MISMATCH")
    else:
        for name in ALGORITHMS:
            print(f"{name}: {hash_bytes(sys.argv[1].encode(), name)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
