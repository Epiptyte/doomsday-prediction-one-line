#!/usr/bin/env python3
"""Doomsday Prediction entry for make.fun.

Prints one line: the day the world ends, with a short funny reason.
The gate requires 1-200 UTF-8 characters; this line is 111.
"""

LINE = "April 1, 2028: the world ends as an April Fools' prank, and nobody believes it until the oceans actually leave."

# Self-check: the line must stay inside the 1-200 character gate.
assert len(LINE) == 111, f"line is {len(LINE)} characters, expected 111"

if __name__ == "__main__":
    print(LINE)
