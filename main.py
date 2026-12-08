#!/usr/bin/env python3
"""Write the houseplant one-liner to the make.fun output directory."""

import os
import sys

ENTRY_NAME = "entry.txt"
DEFAULT_OUT = "/output"


def find_entry():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, ENTRY_NAME)


def deliver():
    with open(find_entry(), "r", encoding="utf-8") as handle:
        line = handle.read()
    if not line.strip():
        print("entry.txt is empty, nothing to deliver", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUT
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, ENTRY_NAME), "w", encoding="utf-8") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(deliver())
