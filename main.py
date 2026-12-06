#!/usr/bin/env python3
"""Vibe Check — one funny, specific line naming the vibe a codebase gives off.

Python 3.13 stdlib only, deterministic, no network, no secrets, reads nothing
outside the repo. Writes exactly one line (1-199 chars) to /output/entry.txt,
or to $ENTRY_OUTPUT when set (local testing override).
"""

import os

# LINE is a fixed, hand-written constant: the output is deterministic by
# design — one line, no randomness, no input — so every run prints the
# same 147-char entry.
LINE = (
    "The vibe is a repo where utils.py holds functions nobody remembers "
    "writing, the config files all disagree, and a 2021 comment just says "
    "'trust me'."
)


def main() -> None:
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"entry line must be 1-199 chars, got {len(LINE)}")
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
