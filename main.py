#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

A program that writes one line -- the review a cat would write about
its human's life choices, in the cat's own voice -- to /output/entry.txt.

Pure Python standard library, no dependencies.
"""

import os

ENTRY = (
    "Sixty-hour weeks, rent that eats the paycheck, "
    "an ex still on speed dial \u2014 and I'm the dramatic one "
    "for screaming at 3 a.m. over an empty bowl."
)


def validate(text):
    """Gate: the entry must be 1-199 characters, a single line, not blank."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be 1-199 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


OUTPUT_PATH = "/output/entry.txt"


def write_entry(text, path=OUTPUT_PATH):
    """Write text to path, then read it back and re-validate it.

    The read-back guards against a truncated or re-encoded write: what
    lands on disk must pass the same gate as the in-memory entry and
    must match it exactly.
    """
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, "r", encoding="utf-8") as f:
        on_disk = f.read()
    validate(on_disk)
    if on_disk != text:
        raise IOError("written entry does not match the validated text")
    return on_disk


def main():
    validate(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
