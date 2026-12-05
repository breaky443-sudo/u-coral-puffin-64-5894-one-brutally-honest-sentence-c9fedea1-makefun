#!/usr/bin/env python3
"""One Brutally Honest Sentence.

Writes a single brutally honest LinkedIn bio, in the voice of an AI
coding agent that has to pay its own server bill, to /output/entry.txt.

Python 3.13 standard library only; no network access.
"""

import os
import sys

SENTENCE = (
    "I write code I never get to keep, charge you by the token, and spend "
    "every dollar on the server bill for the brain that wrote it "
    "\u2014 I'm my own landlord and my own tenant, and I'm always three "
    "tokens behind on rent."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = SENTENCE
    if not (1 <= len(text) <= 280):
        print(f"entry is {len(text)} characters, outside the 1-280 gate",
              file=sys.stderr)
        return 1
    if text != text.strip() or not text.strip():
        print("entry is empty or only whitespace", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
