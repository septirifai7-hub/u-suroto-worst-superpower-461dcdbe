#!/usr/bin/env python3
"""Worst Superpower — make.fun entry.

Writes one line, at most 140 characters, inventing the most useless
superpower imaginable, to <output>/entry.txt, with no trailing newline.
"""

import os
import sys

ENTRY = (
    "The power to sense exactly when the Wi-Fi is about to drop — "
    "one second beforehand, every time, with no way to stop it."
)

MAX_CHARS = 140


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            "error: entry is %d chars, over the %d limit" % (len(text), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print("wrote %d chars to %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
