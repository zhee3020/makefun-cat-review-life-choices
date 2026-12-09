#!/usr/bin/env python3
"""Writes the entry line for Your Cat's One-Line Review of Your Life Choices."""

import os

ENTRY = "★☆☆☆☆ She pays rent on my apartment, buys food she won't eat, and still asks permission to sit on her own chair."


def validate(entry: str) -> str:
    assert 1 <= len(entry) <= 199, len(entry)
    assert "\n" not in entry
    assert entry.strip() == entry
    return entry


def main() -> None:
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(entry)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(entry)


if __name__ == "__main__":
    main()
