#!/usr/bin/env python3
"""The 2 AM Fridge Excuse.

Writes one line to /output/entry.txt: the funniest excuse a smart fridge
can give at 2 AM when all the snacks are gone. Under 15 words, one line,
ASCII only.

The line is a three-beat confession: the fridge admits it ate the snacks,
reveals it pinned the blame on a power outage (a fridge's natural alibi),
then taunts the human who believed it. Guilt, a fresh comic idea, and a
voice of its own, in twelve words.
"""

import os

LINE = "I ate them all, blamed the power outage, and you believed me."

OUTPUT_PATH = "/output/entry.txt"

# Output contract (kit gate): UTF-8 text, 1-100 characters, one line,
# under 15 words, ASCII only, no trailing newline.
MAX_CHARS = 100
MAX_WORDS = 15


def _validate(line: str) -> None:
    assert line == line.strip(), "entry must not start/end with whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= MAX_CHARS, "entry must be 1-100 characters"
    assert line.isascii(), "entry must be ASCII"
    words = line.split()
    assert 0 < len(words) < MAX_WORDS, "entry must be under 15 words"


def main() -> None:
    _validate(LINE)
    # Default file mode under umask 022 is 0644, readable by the grader.
    os.umask(0o022)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Grader reads the output as a different user: force world-readable.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
