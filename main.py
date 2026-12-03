#!/usr/bin/env python3
"""Doomsday prediction entry for make.fun: The End Is Nigh.

Writes one line -- a date the world ends plus a funny reason -- to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Reasoning behind the chosen line (the three candidates I weighed):

  Candidate A -- leap day as a debt collector:
      "The world ends February 29, 2028: leap day finally collects the
       extra day we have been borrowing since Julius Caesar."
      A good twist (a borrowed day finally being collected), but the
      "since Julius Caesar" setup eats characters and the joke needs a
      beat of history to land.

  Candidate B -- Santa cancels Christmas:
      "The world ends December 25, 2027: Santa checks his list twice,
       finds everyone naughty, and cancels Christmas for good."
      Broadly funny and the date fits, but a Christmas apocalypse is a
      familiar gag; of the three, this one is the least original.

  Candidate C (chosen) -- Pi Day:
      "The world ends March 14, 2027: the universe runs out of digits
       on Pi Day and rounds itself down to zero."
      Strongest day-reason fit of the three: March 14 is 3/14, Pi Day --
      the one calendar date that IS a number. Most original, too: pi is
      famously endless, so the universe running out of digits is absurd
      in exactly the right way, and the punchline lands on "zero" -- the
      end of the world as a rounding error. Also the shortest (104 chars),
      which serves the brevity criterion.
"""

import os
import sys

LINE = "The world ends March 14, 2027: the universe runs out of digits on Pi Day and rounds itself down to zero."

MAX_CHARS = 140


def validate(line: str) -> None:
    """Fail hard unless the entry is exactly one non-blank line of <=140 chars."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    line.encode("utf-8")  # must be valid UTF-8


def main() -> None:
    """Write the entry, then round-trip check it.

    After writing entry.txt, read the bytes back from disk and fail hard
    if they are not exactly LINE + "\n". A truncated or corrupted write
    must never reach the judge -- better to exit non-zero with no usable
    output than to ship a broken entry.
    """
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open(path, "rb") as f:
        on_disk = f.read()
    if on_disk != (LINE + "\n").encode("utf-8"):
        raise ValueError("round-trip check failed: entry.txt on disk does not match LINE")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # noqa: BLE001 - fail loudly, never write a bad entry
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1)
