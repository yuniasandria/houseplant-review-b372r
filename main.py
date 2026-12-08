#!/usr/bin/env python3
"""Houseplant's one-line review of its caretaker.

Writes a single review line (at most 199 characters) to the entry file
the harness reads. Pure standard library, deterministic, no network.
"""

import os

LINE = (
    "He named me Fern, waters the fern, and talks to the fern "
    "about his feelings. "
    "I am a pothos, and I have filed a formal complaint with the fern."
)


def main():
    line = LINE.strip()
    if not 1 <= len(line) <= 199:
        raise ValueError("line must be 1 to 199 characters")
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    written = []
    for path in targets:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(line)
            written.append(path)
        except OSError:
            continue
    if not written:
        raise OSError("could not write entry.txt to any output location")


if __name__ == "__main__":
    main()
