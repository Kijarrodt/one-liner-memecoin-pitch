"""One-Line Memecoin Pitch — make.fun bounty entry.

This tiny program holds the entry text for the "One-Line Memecoin Pitch"
competition and writes it, unchanged, to /output/entry.txt.

The pitch invents a brand-new memecoin, "Bagholder's Anonymous (BAG)",
and sells it with a completely straight face: no utility, no roadmap,
no shame — just a shared chart sliding downwards.

Only the Python standard library is used, and the program is fully
deterministic: the same input always produces the same output file.
"""

import os

# The entry text: a memorable coin name plus one deadpan pitch sentence.
ENTRY = (
    "Bagholder's Anonymous (BAG): the first coin with no utility, "
    "no roadmap and no shame \u2014 just you, me, and a chart going "
    "down together."
)

# Competition gate: the entry must be between 1 and 160 characters long.
MIN_LENGTH = 1
MAX_LENGTH = 160

OUTPUT_PATH = "/output/entry.txt"


def check_length(text: str) -> int:
    """Return the character count of ``text``, rejecting out-of-range text.

    The count is in Unicode characters, matching the competition rule.
    """
    length = len(text)
    if length < MIN_LENGTH or length > MAX_LENGTH:
        raise ValueError(
            "Entry is %d characters long, outside the allowed range of "
            "%d-%d characters. Shorten the pitch (or check for stray "
            "whitespace) and try again."
            % (length, MIN_LENGTH, MAX_LENGTH)
        )
    return length


def write_entry(path: str = OUTPUT_PATH) -> int:
    """Validate the entry and write it to ``path``.

    Returns the number of characters written. The output file is made
    world-readable (mode 0644) so the grading sandbox can collect it
    even when it runs as a different user.
    """
    length = check_length(ENTRY)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    return length


def main() -> None:
    """Write the entry and report what was done."""
    length = write_entry()
    print("Wrote %d characters to %s" % (length, OUTPUT_PATH))


if __name__ == "__main__":
    main()
