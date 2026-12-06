#!/usr/bin/env python3
"""Indonesia in One Line — make.fun bounty entry.

Writes a single original line promoting Indonesia to the world
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The gate requires UTF-8 text of 1 to 280 characters, not only
whitespace. The line is a fixed, deterministic constant: the same
bytes on every run.
"""

import os
import sys

# One line, at most 280 characters, promoting Indonesia through a
# concrete, sensory moment: dawn on Mount Bromo. Chosen against the
# judge's brief, in order: it names Indonesia plainly; it shows one
# thing the reader can stand in (a volcanic crater at sunrise,
# coffee in hand) instead of a stack of adjectives; it ends on the
# urge to stay, not leave; every word carries weight; and it sounds
# like someone who was actually there, not a travel-ad slogan.
LINE = (
    "Sunrise on Mount Bromo, Indonesia: you stand above a sea of "
    "volcanic sand, coffee steaming in your hands, as the crater "
    "breathes smoke into a pink sky \u2014 and suddenly the flight "
    "home feels like the wrong direction."
)

MAX_CHARS = 280


def main() -> int:
    line = LINE.strip()
    if not line:
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry line must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: entry line is {len(line)} characters, over the "
            f"{MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod(path, 0o644)
    print(f"wrote {len(line)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
