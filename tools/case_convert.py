#!/usr/bin/env python3
"""Convert identifiers between snake_case, camelCase, PascalCase and kebab-case.

Usage:
    python3 case_convert.py snake "jobSearchResults"
    python3 case_convert.py camel "job_search_results"
"""

import re


def split_words(text: str) -> list:
    spaced = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", text)
    spaced = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1 \2", spaced)
    return [w.lower() for w in re.split(r"[\s_\-]+", spaced) if w]


def to_snake(text: str) -> str:
    return "_".join(split_words(text))


def to_kebab(text: str) -> str:
    return "-".join(split_words(text))


def to_camel(text: str) -> str:
    words = split_words(text)
    if not words:
        return ""
    return words[0] + "".join(w.capitalize() for w in words[1:])


def to_pascal(text: str) -> str:
    return "".join(w.capitalize() for w in split_words(text))


def main() -> int:
    import sys
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    converters = {"snake": to_snake, "kebab": to_kebab, "camel": to_camel, "pascal": to_pascal}
    print(converters[sys.argv[1]](sys.argv[2]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
