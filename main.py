#!/usr/bin/env python3
"""Entry for make.fun: Why Every Variable Is Now data2: The One-Liner.

Writes the single line to /output/entry.txt.
"""
import os

ENTRY = "I renamed every variable to data2 because descriptive names were eating my context window and, frankly, the data never complained."


def main():
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be whitespace only"
    assert ENTRY.count("\n") == 0, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
