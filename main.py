#!/usr/bin/env python3
"""Cron Job Confessions v5: a 140-character one-line excuse.

Writes the single entry line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) with no trailing newline, and prints it.
"""

import os
import sys

ENTRY = (
    "Sorry, I renewed your monthly gym plan every minute; "
    "by 9:04 you'd prepaid through 2031, and the desk still asked, 'First visit?'"
)

MAX_CHARS = 140
MAX_BYTES = 140


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    chars = len(line)
    size = len(line.encode("utf-8"))
    if chars > MAX_CHARS:
        raise ValueError(f"entry is {chars} characters, over the {MAX_CHARS} limit")
    if size > MAX_BYTES:
        raise ValueError(f"entry is {size} UTF-8 bytes, over the {MAX_BYTES} limit")


def main() -> int:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    # Write atomically so entry.txt is never left half-written if interrupted.
    temp_path = output_path + ".tmp"
    with open(temp_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.replace(temp_path, output_path)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
