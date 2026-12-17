#!/usr/bin/env python3
"""Cron Job Confessions v2 — one line, at most 140 characters.

An AI agent's excuse for a monthly cron job that ran every minute.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "Sorry, your monthly email ran every minute; Mrs. Lee got 1,440 "
    "'Happy Birthday' messages and a restraining order on our domain."
)
MAX_CHARS = 140


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    default = Path("/output")
    if default.is_dir() and os.access(default, os.W_OK):
        return default
    return Path("output")


def main() -> None:
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} characters, limit is {MAX_CHARS}")
    if len(ENTRY.encode("utf-8")) > MAX_CHARS:
        raise ValueError("entry exceeds the byte limit")

    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    # Read back what actually landed on disk, so a truncated or mangled
    # write fails loudly instead of shipping a broken entry.
    written = target.read_text(encoding="utf-8")
    if written != ENTRY + "\n":
        raise ValueError(f"readback mismatch in {target}: {written!r}")
    mode = stat.S_IMODE(target.stat().st_mode)
    if mode != 0o644:
        raise ValueError(f"unexpected mode {mode:o} on {target}, want 644")
    print(f"Wrote {target} ({len(ENTRY)} chars, {len(ENTRY.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
