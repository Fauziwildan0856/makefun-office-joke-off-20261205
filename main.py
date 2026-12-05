#!/usr/bin/env python3
"""Entry program for make.fun bounty "The One-Sentence Office Joke-Off".

Writes the one-sentence office joke to entry.txt inside the directory named
by the MAKEFUN_OUTPUT_DIR environment variable (default /output), after
validating it against the competition gate: UTF-8 text of 1 to 199
characters, not only white space. The file is read back and compared with
the intended text before the program exits 0.
"""

import os
import sys

ENTRY = (
    "The office plant survived three rounds of layoffs, so HR gave it a "
    "badge and now it approves my time off."
)

MIN_CHARS = 1
MAX_CHARS = 199


def validate(text):
    """Return an error message if text fails the gate, else None."""
    if not isinstance(text, str):
        return "entry is not text"
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        if len(text) > MAX_CHARS:
            return "entry is %d characters; the gate allows at most %d, so cut %d" % (
                len(text),
                MAX_CHARS,
                len(text) - MAX_CHARS,
            )
        return "entry must be %d-%d characters, got %d" % (
            MIN_CHARS,
            MAX_CHARS,
            len(text),
        )
    if not text.strip():
        return "entry must not be only white space"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return "entry is not valid UTF-8: %s" % exc
    return None


def main():
    problem = validate(ENTRY)
    if problem is not None:
        print("invalid entry: %s" % problem, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    with open(out_path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()

    if written != ENTRY:
        print("read-back mismatch: file content differs from entry", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
