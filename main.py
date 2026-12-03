#!/usr/bin/env python3
"""The One-Line Laugh-Off — make.fun entry.

Writes one original funny line to $OUTPUT_DIR/entry.txt
(default /output/entry.txt). Fully deterministic: the same bytes
on every run, no randomness, no network, no input files.
"""

import os

ENTRY = (
    "I installed a smart lock so I'd never lose my keys again; "
    "now I stand outside asking my own front door for permission "
    "to come home."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the line itself is the entry, byte-exact.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Grader requires the output file to be mode 0644.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
