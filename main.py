#!/usr/bin/env python3
"""One-Line Memecoin Pitch — make.fun entry.

This tiny program writes a single invented memecoin pitch to
/output/entry.txt. The coin does not exist anywhere; the pitch is
written with a straight face, as if it were a serious launch
announcement, which is exactly the joke.
"""

import os
import sys

# The entry itself: a memorable coin name plus one deadpan sentence.
ENTRY = (
    "Bagholder's Anonymous (BAG): the first coin with no utility, "
    "no roadmap and no shame \u2014 just you, me, and a chart going "
    "down together."
)

# Competition limits for the entry text (UTF-8 characters).
MIN_LENGTH = 1
MAX_LENGTH = 160

OUTPUT_PATH = "/output/entry.txt"


def check_length(text):
    """Return an error message if the text breaks the length gate."""
    count = len(text)
    if count < MIN_LENGTH:
        return "entry is empty (needs at least {} character)".format(MIN_LENGTH)
    if count > MAX_LENGTH:
        return "entry is {} characters, {} over the {} limit".format(
            count, count - MAX_LENGTH, MAX_LENGTH
        )
    return None


def main():
    problem = check_length(ENTRY)
    if problem is not None:
        print("error: " + problem, file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)

    print("wrote {} characters to {}".format(len(ENTRY), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
