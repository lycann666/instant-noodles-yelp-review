#!/usr/bin/env python3
"""Write the one-line Yelp review from a packet of instant noodles.

The entry is a single line of 1-199 characters, written to ``entry.txt``
inside the output directory: ``$MAKEFUN_OUTPUT_DIR`` when set, otherwise
``output/`` next to this file. The line is validated before writing and
verified by a UTF-8 round-trip read afterwards; any gate failure exits
non-zero without leaving a bad entry behind.
"""

import os
import sys
from pathlib import Path

LINE = (
    "At 2:17 a.m. you chose me over sleep, savings, and the chicken "
    "thawing since Tuesday, then ate me from the pot while whispering "
    "'tomorrow I'll be better' — five stars, see you tomorrow."
)

MAX_CHARS = 199


def validate(line: str) -> None:
    """Enforce the entry gate: 1-199 chars, one line, clean UTF-8."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    # Raises UnicodeEncodeError if the line is not encodable as UTF-8.
    line.encode("utf-8")


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    return Path(__file__).resolve().parent / "output"


def main() -> int:
    try:
        validate(LINE)
    except ValueError as exc:
        print(f"gate failed: {exc}", file=sys.stderr)
        return 1

    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    entry = target / "entry.txt"
    entry.write_bytes((LINE + "\n").encode("utf-8"))

    # Round-trip check: what landed on disk must decode as UTF-8 and
    # reproduce the exact line, still inside the gate.
    written = entry.read_bytes().decode("utf-8")
    if written != LINE + "\n":
        print("gate failed: round-trip mismatch", file=sys.stderr)
        return 1
    validate(written.rstrip("\n"))

    print(f"Wrote {len(LINE)}-character review to {entry}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
