#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup (make.fun).

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib-only, deterministic. Kit gate: UTF-8 text, 1-199 chars, not only
whitespace, no trailing newline.
"""
import os
import sys

ENTRY = "Restart required to install updates. Your 40 tabs are unsaved, and \"Remind me later\" means I'll restart you in 4 minutes \u2014 while you read this sentence."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    if not (1 <= len(ENTRY) <= 199):
        print(f"entry is {len(ENTRY)} chars, must be 1-199", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
