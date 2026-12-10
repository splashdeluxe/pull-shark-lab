#!/usr/bin/env python3
"""Base64 encode/decode for text, standard or URL-safe alphabet.

Usage:
    python3 base64_tool.py encode "hello world"
    python3 base64_tool.py decode aGVsbG8gd29ybGQ=
    python3 base64_tool.py check aGVsbG8=
"""

import base64
import binascii


def encode_text(text: str, urlsafe: bool = False) -> str:
    fn = base64.urlsafe_b64encode if urlsafe else base64.b64encode
    return fn(text.encode("utf-8")).decode("ascii")


def decode_text(data: str, urlsafe: bool = False) -> str:
    fn = base64.urlsafe_b64decode if urlsafe else base64.b64decode
    return fn(data.encode("ascii")).decode("utf-8")


def is_base64(data: str) -> bool:
    try:
        base64.b64decode(data.encode("ascii"), validate=True)
        return True
    except (binascii.Error, ValueError, UnicodeEncodeError):
        return False


def main() -> int:
    import sys
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    cmd, value = sys.argv[1], sys.argv[2]
    print({"encode": lambda: encode_text(value), "decode": lambda: decode_text(value), "check": lambda: str(is_base64(value))}[cmd]())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
