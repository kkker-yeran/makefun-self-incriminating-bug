#!/usr/bin/env python3
"""A self-incriminating bug report subject line.

Writes the entry (max 200 characters, one line) to /output/entry.txt
by default, or to a path given with --output.
"""

import argparse
import os
import stat
import sys
from pathlib import Path

MAX_CHARS = 200
DEFAULT_OUTPUT = "/output/entry.txt"

# The line is assembled from its beats: the deletion, the staging mix-up,
# the CAPTCHA confirm, and the plea.
OPENING = "[BUG] I deleted the prod database thinking it was staging"
BEATS = [
    "then typed its name to confirm thinking that was the CAPTCHA",
    "requesting a rollback and witness protection",
]
# Cues the joke cannot lose in a future edit.
REQUIRED_CUES = ("prod database", "staging", "CAPTCHA", "rollback")


def build_entry() -> str:
    """Assemble the entry line from its component beats."""
    return f"{OPENING}, {'; '.join(BEATS)}."


def validate(line: str) -> None:
    if not line:
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("entry must be exactly one line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if not line.isascii():
        raise ValueError("entry must be plain ASCII for safe judging")
    if line[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    for cue in REQUIRED_CUES:
        if cue not in line:
            raise ValueError(f"entry must keep the {cue!r} cue")
    if ".." in line or ",," in line or " :" in line:
        raise ValueError("entry must not contain doubled punctuation")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; maximum is {MAX_CHARS}"
        )


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the entry line."
    )
    parser.add_argument(
        "--output",
        default=DEFAULT_OUTPUT,
        help=f"output file path (default: {DEFAULT_OUTPUT})",
    )
    args = parser.parse_args(argv)

    line = build_entry()
    try:
        validate(line)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(line + "\n", encoding="utf-8")
    os.chmod(output, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
