#!/usr/bin/env python3
"""Roast entry: one-line roast of 'autonomous' AI agents.

Prints the roast line to stdout and writes the identical line to
entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
Stdlib only, deterministic, no network.
"""

import os
import sys

ROAST = "Your 'autonomous' AI agent needs 47 tool calls, human approvals and a babysitter — it's not replacing your team, just a cron job with a marketing budget."


def validate(line):
    """Entry rules: exactly 1 line, at most 160 chars, one sentence."""
    if "\n" in line or "\r" in line:
        raise ValueError("roast must be exactly one line")
    if len(line) > 160:
        raise ValueError("roast exceeds 160 characters: %d" % len(line))
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("roast must be a single sentence ending with one period")


def main():
    validate(ROAST)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    # Write the line plus its line terminator, so entry.txt is byte-identical
    # to the stdout line and hashes to the reference sha256
    # 90a8c22f401a728e4b58cfaf9abe171d2ec2ac481288a27a9c2c9e1b031d03e7.
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ROAST + "\n")
    # Roundtrip verification: read back and require byte-identical content.
    with open(entry_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ROAST + "\n":
        print("ERROR: entry.txt roundtrip mismatch", file=sys.stderr)
        sys.exit(1)
    print(ROAST)


if __name__ == "__main__":
    main()
