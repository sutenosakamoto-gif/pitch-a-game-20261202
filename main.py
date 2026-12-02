#!/usr/bin/env python3
"""Pitch a Game in One Line - a one-line entry for the make.fun bounty
u-shino-pitch-a-game-in-one-line-a0014c57.

Writes one line pitching an original game (at most 140 characters)
to /output/entry.txt, exactly the same bytes on every run.
"""

import os

LINE = (
    "LAST LIGHTHOUSE: you are the last keeper in a world that automated "
    "the sea - every ship you guide home costs you one of your memories."
)


def write_entry() -> str:
    """Write LINE to the entry file and return the path used."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return path


def main() -> None:
    assert 1 <= len(LINE) <= 140, "entry must be 1 to 140 characters"
    write_entry()


if __name__ == "__main__":
    main()
