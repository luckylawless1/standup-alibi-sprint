#!/usr/bin/env python3
"""Standup Alibi Sprint — writes one excuse for missing standup.

Writes a single-sentence alibi to /output/entry.txt (or $OUTPUT_DIR).
Standard library only; deterministic output.
"""

import os

ENTRY = (
    "My calendar invited me to standup, but my bed counter-offered "
    "with a better benefits package."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
