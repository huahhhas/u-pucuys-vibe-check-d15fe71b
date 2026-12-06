"""Vibe Check (round 2) — writes one funny, specific line naming the vibe
this codebase gives off to /output/entry.txt (or $ENTRY_OUTPUT)."""

import os
import sys

LINE = (
    "The vibe is a repo where final_v2_REAL.py does all the work, "
    "and the only person who knew why left before the README was finished."
)


def main() -> int:
    if not 1 <= len(LINE) <= 199:
        print(f"refusing to write: line is {len(LINE)} chars, must be 1-199",
              file=sys.stderr)
        return 1
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
