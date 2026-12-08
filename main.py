#!/usr/bin/env python3
"""Houseplant's one-line review of its caretaker.

Writes a single line (at most 199 characters) to entry.txt:
the performance review the houseplant would write about its
caretaker, in the plant's own voice.

The line is a deadpan observation from the plant's point of view:
one counted detail (watered twice this year) and one twist
(the cat did one of the waterings). No trailing newline is written,
so the file holds exactly the line the judge compares.
"""

import os
import sys

LINE = "I have been watered twice this year, once by the cat knocking over his glass."


def main() -> int:
    if not (1 <= len(LINE) <= 199):
        print(f"entry must be 1-199 characters, got {len(LINE)}", file=sys.stderr)
        return 1
    if LINE != LINE.strip() or not LINE.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    try:
        LINE.encode("utf-8")
    except UnicodeEncodeError:
        print("entry must be UTF-8 text", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
