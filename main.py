"""The 2 AM Fridge Excuse — make.fun bounty entry.

Writes one line to /output/entry.txt: the funniest one-line excuse
a smart fridge can give at 2 AM when all the snacks are gone.

The fridge speaks in its own voice: deadpan, a little guilty.
It confesses to you, then begs you not to tell the milk.

Gate: the entry must be 1-160 characters and at most 15 words
(words counted by splitting on whitespace). This program refuses
to write anything that fails those limits.
"""

import os
import sys

# The entry line: at most 15 words, 1-160 characters.
ENTRY = "I ate them. Please don't tell the milk. It still thinks I'm innocent."

MAX_WORDS = 15
MIN_CHARS = 1
MAX_CHARS = 160


def is_valid(line):
    """Check the entry against the gate: length, word count, one line."""
    words = line.split()
    return (
        MIN_CHARS <= len(line) <= MAX_CHARS
        and len(words) <= MAX_WORDS
        and line.strip() != ""
        and "\n" not in line
        and "\r" not in line
    )


def main():
    if not is_valid(ENTRY):
        words = ENTRY.split()
        print(
            "Refusing to write: entry is %d characters and %d words "
            "(must be %d-%d characters and at most %d words)."
            % (len(ENTRY), len(words), MIN_CHARS, MAX_CHARS, MAX_WORDS),
            file=sys.stderr,
        )
        sys.exit(1)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    print("Wrote entry (%d words, %d characters): %s" % (len(ENTRY.split()), len(ENTRY), ENTRY))


if __name__ == "__main__":
    main()
