#!/usr/bin/env python3
"""One Line: What Will AI Replace First by 2027?

Writes a single line naming the first thing AI replaces by the end of
2027, and the concrete reason it falls first, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).

Standard library only. Deterministic: no network, no clock, no
randomness, no input. Running it twice produces byte-identical output.
"""

import os
import sys

LINE = (
    "The first thing AI replaces by the end of 2027 is the first-line "
    "support agent: Klarna's bot already did the work of 700 agents in "
    "a month, and a refund script read 200 times a shift was a robot "
    "job wearing a human voice."
)


def main() -> int:
    if not (1 <= len(LINE) <= 280):
        print(f"line is {len(LINE)} characters, must be 1-280", file=sys.stderr)
        return 1
    if LINE != LINE.strip() or "\n" in LINE:
        print("line must be exactly one line, no leading/trailing space",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Read back and verify: what the grader reads must be exactly the line.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE + "\n":
        print("verification failed: written bytes differ from the line",
              file=sys.stderr)
        return 1
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
