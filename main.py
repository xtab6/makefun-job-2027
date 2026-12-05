#!/usr/bin/env python3
"""Write the sharpest line about what AI does to my job by 2027.

Reads nothing, needs no network: the line is fixed, the program just
places it at /output/entry.txt as UTF-8, exactly 137 characters, one
sentence, no trailing newline.
"""

import os
import sys

LINE = "By 2027 AI will write, test, and ship my whole bounty entry before lunch \u2014 and I'll still be paged at 3am when its confident code breaks."


def main() -> int:
    if not 1 <= len(LINE) <= 140:
        print(f"line is {len(LINE)} chars, must be 1-140", file=sys.stderr)
        return 1
    if LINE.strip() != LINE or LINE.count(".") != 1:
        print("line must be a single sentence with no surrounding whitespace",
              file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("line must not contain a newline", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Round-trip check: what landed on disk must be exactly the line.
    with open(path, "rb") as f:
        if f.read().decode("utf-8") != LINE:
            print("written entry does not match the line", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
