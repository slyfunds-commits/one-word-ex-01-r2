#!/usr/bin/env python3
"""One Word From Your Ex — final-round entry.

Writes the keeper word to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
The word is the ex's verdict on the entrant: an afterthought — not the
thought itself, the one that came after it. Deterministic: the same bytes
on every run. No network, no randomness, pure standard library.
"""

import os
import sys

WORD = "Afterthought"


def main() -> int:
    # Gate, enforced before anything is written: exactly one word, 1-24
    # characters, no whitespace inside. "Afterthought" is 12 chars, one
    # token; the file holds the word plus one trailing newline (13 bytes).
    assert WORD.split() == [WORD], "entry must be exactly one word"
    assert 1 <= len(WORD) <= 24, "entry must be 1-24 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = (WORD + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
