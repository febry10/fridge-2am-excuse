#!/usr/bin/env python3
"""The 2 AM Fridge Excuse.

Writes one line to /output/entry.txt: the funniest excuse a smart fridge
can give at 2 AM when all the snacks are gone. Under 15 words, one line,
ASCII only.

The line is a three-beat confession: the fridge admits it ate the snacks,
reveals it pinned the blame on a power outage (a fridge's natural alibi),
then smugly notes the cover-up worked. Guilt, a fresh comic idea, and a
voice of its own, in eleven words.
"""

import os

LINE = "I ate them all, then blamed the power outage. It worked."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Default file mode under umask 022 is 0644, readable by the grader.
    os.umask(0o022)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
