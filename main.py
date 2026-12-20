#!/usr/bin/env python3
"""Toddler's One-Line Negotiation — make.fun entry.

Writes the one line to entry.txt in the output directory (/output in
the grader, $MAKEFUN_OUTPUT_DIR when set locally). The gate wants
UTF-8 text of 1 to 120 characters; the line is checked before writing.
"""

import os
import sys

# A real toddler negotiates like a tiny mob boss: a precise offer,
# an inflated price, and a secrecy clause. Peas for two readings of
# the dinosaur book, and Mom never hears about it.
LINE = (
    "Okay, deal: I eat three peas, you read the dinosaur book twice, "
    "and nobody tells Mom."
)

MAX_CHARS = 120


def output_dir() -> str:
    """Where the grader expects entry.txt, overridable for local runs."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(f"line is {len(LINE)} chars, limit is {MAX_CHARS}", file=sys.stderr)
        return 1
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
