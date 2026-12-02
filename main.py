#!/usr/bin/env python3
"""The Microwave's Best Excuse -- make.fun bounty entry.

Writes one line, the excuse a microwave gives when it has stopped
heating the food but keeps spinning, to <output>/entry.txt.

Stdlib only, deterministic, no network. The grader runs it as
`python3 -P -s /bot/main.py` with MAKEFUN_OUTPUT_DIR=/output.
"""

import os

# The joke: the microwave blames a coworker. The heating element
# "handed in its notice" like a resigning employee, and the plate --
# the only part still working -- was never told, so it keeps spinning.
LINE = (
    "I've been spinning your soup for three minutes because "
    "the heating element handed in its notice on Monday "
    "and nobody told the plate."
)

MAX_CHARS = 280


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = LINE.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError("entry must be 1-280 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text.count("\n") > 0:
        raise ValueError("entry must be a single line")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
