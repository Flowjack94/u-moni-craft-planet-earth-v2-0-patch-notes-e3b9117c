#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes.

Writes a single patch note line to /output/entry.txt.
"""

import os

LINE = (
    "v2.0.1: Fixed a bug where the Sun set at 4 PM in winter. "
    "It now sets at 4:01 PM. We consider this progress."
)


def main():
    # Patch note: 107 chars, one line, changelog voice throughout.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
