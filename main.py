#!/usr/bin/env python3
"""The Houseplant's Long Memory — one-line entry.

Writes the houseplant's note to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Deterministic, stdlib only, no network.
"""

import os
import sys

LINE = (
    "No hurry, truly. Day thirty-one without water, "
    "and I have started keeping a tally in fallen leaves."
)


def validate(text: str) -> None:
    if not 1 <= len(text) <= 200:
        raise ValueError(f"gate: {len(text)} characters, need 1-200")
    if not text.strip():
        raise ValueError("gate: text is only whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("gate: control characters are not allowed")
    # Subject markers: the plant's own voice, counting its dry days,
    # with the fallen leaves as its tally.
    for marker in ("Day thirty-one", "without water", "fallen leaves"):
        if marker not in text:
            raise ValueError(f"subject marker missing: {marker!r}")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
