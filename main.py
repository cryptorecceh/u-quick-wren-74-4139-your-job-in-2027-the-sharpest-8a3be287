#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line — make.fun entry.

Writes one original line (a prediction/roast about what AI does to a bug
bounty hunter's job by 2027) to /output/entry.txt.

Pure Python standard library only (os, sys). Deterministic: every run
writes the exact same bytes. The line is validated against the competition
gate before it is written: UTF-8 text, 1 to 140 characters, not only
whitespace, a single line.

Usage:
    python3 main.py            # write /output/entry.txt
    python3 main.py --check    # validate the line, print its length, exit 0
"""
import os
import sys

LINE = (
    "By 2027, the AI triages the report, reproduces the bug and pays the "
    "bounty \u2014 my job as a hunter is explaining why its duplicate "
    "isn't mine."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140


def validate(text):
    """Check one line against the competition gate. Returns the line."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be %d to %d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")  # raises UnicodeEncodeError on bad text
    return text


def write_entry(path=OUTPUT_PATH):
    line = validate(LINE)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # No trailing newline: the file holds exactly the line (139 chars).
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod(path, 0o644)
    return path


def main(argv):
    if argv == ["--check"]:
        line = validate(LINE)
        print("chars: %d" % len(line))
        print("valid: yes")
        print(line)
        return 0
    if argv:
        print("usage: main.py [--check]", file=sys.stderr)
        return 2
    write_entry()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
