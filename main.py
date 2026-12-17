#!/usr/bin/env python3
"""Write a one-line cron-job confession entry for make.fun.

The entry is a single line of at most 140 characters and at most
140 bytes when encoded as UTF-8. It is written to ``entry.txt``
inside ``$MAKEFUN_OUTPUT_DIR`` (falling back to ``/output``) with
mode 0644, and also printed to stdout.
"""

import os
import stat
import sys

ENTRY = (
    "Sorry, I ordered Mr. Ortiz's monthly milk every minute; "
    "by noon his porch held 720 gallons, so he handed them out "
    "like parade candy."
)

MAX_CHARACTERS = 140
MAX_BYTES = 140


def validate(entry):
    """Raise ValueError unless *entry* fits the one-line gate."""
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARACTERS:
        raise ValueError(
            "entry is %d characters; limit is %d"
            % (len(entry), MAX_CHARACTERS)
        )
    encoded = entry.encode("utf-8")
    if len(encoded) > MAX_BYTES:
        raise ValueError(
            "entry is %d bytes; limit is %d" % (len(encoded), MAX_BYTES)
        )
    return encoded


def main():
    encoded = validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    # Create the file with its final mode in one step, then enforce
    # 0644 explicitly in case the file already existed with a
    # different mode.
    mode = stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH
    fd = os.open(output_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, mode)
    with os.fdopen(fd, "wb") as handle:
        handle.write(encoded)
    os.chmod(output_path, mode)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
