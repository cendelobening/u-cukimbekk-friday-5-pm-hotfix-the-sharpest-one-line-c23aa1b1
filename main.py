#!/usr/bin/env python3
"""Write the sharpest one-line commit message for a Friday 5 PM hotfix.

Pure standard library. Writes exactly one line to /output/entry.txt,
validates the competition gate (UTF-8, 1-100 chars, non-whitespace,
commit-subject style), and leaves the file world-readable (0644).
"""

import os
import sys

# The line itself: what broke (the Friday 5 PM deploy) and that it is
# fixed (prod is back), in as few hard words as possible. The hour is
# the joke; no pun bolted on.
SUBJECT = "fix"
ACTION = "revert Friday 5 PM deploy"
OUTCOME = "prod is back"
LINE = f"{SUBJECT}: {ACTION}; {OUTCOME}"
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 100


def validate(line):
    """Enforce the gate and commit-subject conventions on the entry line."""
    if line != line.strip():
        raise ValueError("entry line must not start or end with whitespace")
    if not line.strip():
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line exceeds {MAX_CHARS} characters")
    if line.endswith("."):
        raise ValueError("commit subjects do not end with a period")
    if "!" in line:
        raise ValueError("no exclamation marks doing the work of precision")
    if ":" not in line:
        raise ValueError("commit subject needs a conventional type prefix")
    return line


def write_entry(line, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)


def read_back(path):
    with open(path, "rb") as handle:
        raw = handle.read()
    return raw.decode("utf-8")


def main():
    try:
        line = validate(LINE)
    except ValueError as exc:
        print(f"invalid entry line: {exc}", file=sys.stderr)
        raise SystemExit(1)
    write_entry(line, OUTPUT_PATH)
    text = read_back(OUTPUT_PATH)
    if text != line + "\n":
        raise SystemExit("read-back mismatch")
    byte_count = len(text.encode("utf-8"))
    print(f"wrote {len(line)} chars ({byte_count} bytes) to {OUTPUT_PATH}")
    print(line)


if __name__ == "__main__":
    main()
