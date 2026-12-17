#!/usr/bin/env python3
"""A confession, delivered on schedule whether anyone asked or not.

The cron job has one job here: check its single sentence is fit to
publish, drop it into the output folder as entry.txt, and echo it.
"""

import os
import stat
import sys
from pathlib import Path

# The whole entry. Everything else in this file is plumbing around it.
ENTRY = (
    "Sorry, I rotated your monthly password every minute; "
    "by 9:04 you were locked out, with 63 sticky notes spelling a ransom note."
)

BUDGET = 140  # hard ceiling, counted two ways: characters and UTF-8 bytes


def audit(text):
    """Return a list of complaints about text; empty means it may ship."""
    gripes = []
    if not text.strip():
        gripes.append("entry is empty")
    if len(text) > BUDGET:
        gripes.append(f"{len(text)} characters exceeds the {BUDGET} limit")
    encoded = text.encode("utf-8")
    if len(encoded) > BUDGET:
        gripes.append(f"{len(encoded)} UTF-8 bytes exceeds the {BUDGET} limit")
    for ch in text:
        if ch in "\n\r\t" or ord(ch) < 0x20 or ord(ch) == 0x7F:
            gripes.append(f"forbidden control character U+{ord(ch):04X}")
            break
    return gripes


def destination():
    """Where entry.txt belongs: the harness folder, else plain /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main():
    problems = audit(ENTRY)
    if problems:
        for problem in problems:
            print(f"refusing to publish: {problem}", file=sys.stderr)
        return 1

    folder = destination()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    # Write beside the target, then swap into place: a crash halfway
    # through can never leave a truncated confession behind. The bytes
    # are exact, deliberately with no trailing newline tacked on.
    staging = folder / ".entry.txt.partial"
    staging.write_bytes(ENTRY.encode("utf-8"))
    os.chmod(staging, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    os.replace(staging, target)

    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
