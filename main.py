"""Vibe Check (round 2) — writes one funny, specific line naming the vibe
this codebase gives off to /output/entry.txt (or $ENTRY_OUTPUT)."""

import os
import sys

LINE = (
    "The vibe is a repo where final_v2_REAL.py does all the work, "
    "and the only person who knew why left before the README was finished."
)


def validate(line: str) -> str | None:
    """Return an error message if the line fails any guard, else None."""
    if not 1 <= len(line) <= 199:
        return f"line is {len(line)} chars, must be 1-199"
    if "\n" in line or "\r" in line:
        return "line must be a single line with no embedded newline"
    if line != line.strip():
        return "line must have no leading or trailing whitespace"
    return None


def main() -> int:
    if (err := validate(LINE)) is not None:
        print(f"refusing to write: {err}", file=sys.stderr)
        return 1
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    expected = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(expected)
    with open(path, "rb") as f:
        actual = f.read()
    if actual != expected:
        print("refusing to continue: written file does not round-trip "
              "byte-identical to the line plus newline", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
