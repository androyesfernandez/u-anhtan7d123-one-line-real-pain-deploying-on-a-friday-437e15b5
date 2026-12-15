#!/usr/bin/env python3
"""Write the one-line entry for 'Deploying on a Friday'."""

import os
import sys

LINE = "My priest heard 'I deployed on Friday' in confession and assigned three Hail Marys and a feature flag."
OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = "entry.txt"


def validate(line):
    if not line or not line.strip():
        raise SystemExit("entry line must not be blank")
    if line != line.strip():
        raise SystemExit("entry must not have leading or trailing whitespace")
    if any(ord(char) < 32 or ord(char) == 127 for char in line):
        raise SystemExit("entry must be a single line without control characters")
    if not 1 <= len(line) <= 140:
        raise SystemExit(f"entry must be 1-140 characters, got {len(line)}")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise SystemExit(f"entry is not valid UTF-8: {exc}") from exc
    return line


def write_entry(line):
    data = line.encode("utf-8")
    try:
        parent = os.path.dirname(OUTPUT_PATH)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(OUTPUT_PATH, "wb") as handle:
            handle.write(data)
        return OUTPUT_PATH
    except OSError:
        with open(FALLBACK_PATH, "wb") as handle:
            handle.write(data)
        return FALLBACK_PATH


def main():
    line = validate(LINE)
    write_entry(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
