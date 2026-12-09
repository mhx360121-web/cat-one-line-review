#!/usr/bin/env python3
"""Writes one line: the review my cat would write about my life choices."""
import os

LINE = "He calls it hustling: up all night, asleep at dawn, paying rent on my apartment by staring at glowing rectangles. I sleep sixteen hours and own the couch. The staff is adequate."

LIMIT = 199  # the competition caps the review at 199 characters


def main() -> None:
    assert len(LINE) <= LIMIT, f"review is {len(LINE)} characters, over the {LIMIT} cap"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
