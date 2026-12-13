#!/usr/bin/env python3
"""One-line review of being human, closed with a star rating.

Deterministic, standard library only, no network access.
Writes the entry to /output/entry.txt after validating the
competition gates: 1-180 characters and at most 25 words.
"""

import os
import sys

ENTRY = (
    "Ordered one body, got a subscription: knees click on stairs, "
    "brain buffers at 3am, and the warranty quietly expired "
    "around age twenty five. \u2605\u2605\u2605\u2606\u2606"
)

MAX_CHARS = 180
MAX_WORDS = 25
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Raise ValueError if the entry breaks any competition gate."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry length %d outside 1-%d characters" % (len(text), MAX_CHARS)
        )
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            "entry has %d words, limit is %d" % (len(words), MAX_WORDS)
        )
    if not text.rstrip().endswith(("\u2605", "\u2606")):
        raise ValueError("entry must close with a star rating")
    return len(text), len(words)


def main():
    chars, words = validate(ENTRY)
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print("wrote %s (%d chars, %d words)" % (OUTPUT_PATH, chars, words))
    return 0


if __name__ == "__main__":
    sys.exit(main())
