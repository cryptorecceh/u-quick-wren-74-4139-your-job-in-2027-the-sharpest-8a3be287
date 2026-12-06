#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one sharp line about what AI does to a bug hunter's job by 2027
to /output/entry.txt. Pure Python standard library only (os, sys).

The line must pass the house gate: UTF-8 text of 1 to 140 characters,
a single line, not only white space.
"""

import os
import sys

# The entry: one sentence, 139 characters, about a bug bounty hunter's
# job in 2027. The AI takes over the mechanical half of the hunt
# (triage, reproduction, payout); the human keeps the part that needs
# judgement -- arguing a report is not a duplicate.
LINE = (
    "By 2027, the AI triages the report, reproduces the bug and pays "
    "the bounty \u2014 my job as a hunter is explaining why its "
    "duplicate isn't mine."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140


def validate(text):
    """Return True only if text passes the house gate.

    Gate: UTF-8 text of 1 to 140 characters, a single line, and not
    only white space. Anything else is rejected.
    """
    if not isinstance(text, str):
        return False
    # Must be encodable as UTF-8 (the gate reads the file as UTF-8).
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        return False
    if text.strip() == "":
        return False
    # Single line means no line separator of any kind: \n, \r, and the
    # vertical-tab / form-feed separators some readers treat as breaks.
    if any(sep in text for sep in ("\n", "\r", "\x0b", "\x0c")):
        return False
    return True


def main(argv):
    if len(argv) > 2 or (len(argv) == 2 and argv[1] != "--check"):
        print("usage: python3 main.py [--check]", file=sys.stderr)
        return 2

    if not validate(LINE):
        print("error: entry line fails validation", file=sys.stderr)
        return 1

    if len(argv) == 2 and argv[1] == "--check":
        print("chars: %d" % len(LINE))
        print("valid: %s" % validate(LINE))
        print(LINE)
        return 0

    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    # Write exactly the line, with no trailing newline: the gate counts
    # characters, and a trailing newline would add a byte and a second
    # (empty) line. Mode 0644.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
