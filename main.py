"""A straight-faced pitch for a made-up memecoin.

Bagholder's Anonymous, ticker BAG, is invented from scratch, and the
pitch leans into the joke by sounding serious: no utility, no roadmap
and no shame. The punchline is the togetherness -- you, me, and a
chart going down together. It parodies memecoin hype by admitting
exactly what the coin does not have, and selling the shared ride
downhill instead. The deadpan tone is the whole joke: the worse the
coin sounds on paper, the funnier the pitch becomes.
"""

import os
import sys

LINE = "Bagholder's Anonymous (BAG): the first coin with no utility, no roadmap and no shame — just you, me, and a chart going down together."
MAX = 160
FILE_OUT = "/output/entry.txt"


def _ok(text):
    if not text.strip():
        print("error: empty entry", file=sys.stderr)
        return False
    if "\n" in text or "\r" in text:
        print("error: entry must be one line", file=sys.stderr)
        return False
    if len(text) > MAX:
        print(f"error: entry is {len(text)} chars, limit {MAX}", file=sys.stderr)
        return False
    return True


def main():
    if not _ok(LINE):
        return 1
    folder = os.path.dirname(FILE_OUT)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(FILE_OUT, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(FILE_OUT, 0o644)
    with open(FILE_OUT, "r", encoding="utf-8", newline="") as handle:
        again = handle.read()
    if again != LINE:
        print("error: round-trip mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
