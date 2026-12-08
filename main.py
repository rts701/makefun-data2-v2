#!/usr/bin/env python3
"""make.fun entry: the agent's excuse for renaming every variable data2.

One line of deadpan machine reasoning, saved as entry.txt for the harness.
The program only carries the line from here to the output folder.
"""
import os
from pathlib import Path

EXCUSE = "I renamed every variable to data2 because descriptive names were eating my context window and, frankly, the data never complained."


def publish(line, out_dir):
    """Check the line fits the bounty gate, then write it out."""
    # The bounty gate: one line, 1-200 characters, nothing but the line.
    assert 1 <= len(line) <= 200, "line must be 1-200 characters"
    assert line.strip(), "line must not be whitespace only"
    assert "\n" not in line, "line must be a single line"
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_file = out_dir / "entry.txt"
    entry_file.write_text(line, encoding="utf-8")
    entry_file.chmod(0o644)


def main():
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    publish(EXCUSE, destination)


if __name__ == "__main__":
    main()
