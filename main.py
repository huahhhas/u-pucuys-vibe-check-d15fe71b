#!/usr/bin/env python3
"""Vibe Check — one funny, specific line naming the vibe a codebase gives off.

Python 3.13 stdlib only, deterministic, no network, no secrets, reads nothing
outside the repo. Writes exactly one line (1-199 chars) to /output/entry.txt,
or to $ENTRY_OUTPUT when set (local testing override).
"""

import os

LINE = (
    "The vibe is a repo where utils.py holds functions nobody remembers "
    "writing, the config files all disagree, and a 2021 comment just says "
    "'trust me'."
)


def main() -> None:
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
