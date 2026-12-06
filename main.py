#!/usr/bin/env python3
"""Doomsday Prediction entry for make.fun.

Writes the one-line prediction to /output/entry.txt, the file the sealed
scorer and the judge read. The line is exactly 120 characters.
"""

import os

# The em-dash below is U+2014 and must stay exactly that byte: the hunt
# report (§7) warns never to replace it with a hyphen "-". The judge reads
# only this text, 1-200 UTF-8 characters; this line is exactly 120.
LINE = "December 22, 2032: asteroid 2024 YR4, downgraded to zero in February, returns on schedule to file an appeal — in person."

def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
