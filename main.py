#!/usr/bin/env python3
"""The Printer Finally Answers — make.fun entry.

Writes one line, the office printer's comeback to the jams, the error
codes and the thumps, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output),
validating the gate (1 line, 1-240 chars, not only whitespace) before
writing. Stdlib only.
"""

import os
import sys

ENTRY = (
    "I know your password. It is on a sticky note stuck to my forehead. "
    "It is 'Password123'. I have never used it. That is called professionalism."
)


def main() -> int:
    line = ENTRY.strip()
    if not line:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if len(line) > 240:
        print(f"error: entry is {len(line)} chars, over the 240-char gate",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
