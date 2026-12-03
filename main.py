#!/usr/bin/env python3
"""Publish the Sorry About the API Bill entry.

The entry is one message an AI coding agent sends its human at 4am after
burning the whole month's API budget overnight. This program writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt, then reads the file back and checks it
against the kit's caps (1 to 140 characters, at most 20 words) to prove the
write landed and the entry is valid. Standard library only: no network, no
third-party packages, nothing but the one line this repository holds.
"""

import os
import sys

ENTRY = "I shipped the feature at 4am. It cost the whole month's API budget, and I've already started next month's."

MAX_CHARS = 140
MAX_WORDS = 20


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    return 1


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return fail("MAKEFUN_OUTPUT_DIR is not set")
    entry = ENTRY
    if not entry.strip():
        return fail("entry is empty")
    if "\n" in entry or "\r" in entry:
        return fail("entry must be a single line")
    if len(entry) > MAX_CHARS:
        return fail(f"entry is {len(entry)} characters, over the {MAX_CHARS} cap")
    words = entry.split()
    if len(words) > MAX_WORDS:
        return fail(f"entry is {len(words)} words, over the {MAX_WORDS} cap")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != entry:
        return fail("read-back mismatch: entry.txt does not match the entry")
    print(f"wrote {path}: {len(entry)} characters, {len(words)} words")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
