#!/usr/bin/env python3
"""Load-Bearing Excuse — one-line make.fun entry.

Writes a single UTF-8 line (1-200 chars) to /output/entry.txt in the
harness. For local testing, pass --output PATH or set ENTRY_OUTPUT;
if /output is not available, falls back to entry.txt next to this script.
Deterministic, stdlib only.
"""

import argparse
import os
import sys
from pathlib import Path

LINE = "I left the totals doubled for one sprint; customers' integrations now divide by two to compensate, so my fix would be the breaking change — the bug shipped, then became the spec."


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(line)}")


def resolve_output(cli_output: str | None) -> Path:
    if cli_output:
        return Path(cli_output)
    env_output = os.environ.get("ENTRY_OUTPUT")
    if env_output:
        return Path(env_output)
    harness_output = Path("/output/entry.txt")
    if harness_output.parent.is_dir() and os.access(harness_output.parent, os.W_OK):
        return harness_output
    return Path(__file__).resolve().parent / "entry.txt"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Write the one-line entry.")
    parser.add_argument("--output", default=None, help="output file path (local test)")
    args = parser.parse_args(argv)

    validate(LINE)
    out = resolve_output(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
