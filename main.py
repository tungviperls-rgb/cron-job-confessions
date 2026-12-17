"""Cron Job Confessions entry.

Writes one line: the excuse an AI agent gives after its cron job
ran every minute instead of once a month.
"""

import os
import stat

ENTRY = (
    "Sorry, * * * * * looked like a five-star rating, "
    "so your monthly job ran 1,440 times by midnight."
)

MAX_CHARACTERS = 140


def output_directory():
    """Return the directory the grader expects entry.txt in."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        os.makedirs(configured, exist_ok=True)
        return configured
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output"
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    line = ENTRY.strip()
    assert 1 <= len(line) <= MAX_CHARACTERS, len(line)
    assert len(line.encode("utf-8")) <= MAX_CHARACTERS
    assert "\n" not in line

    path = os.path.join(output_directory(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(line)


if __name__ == "__main__":
    main()
