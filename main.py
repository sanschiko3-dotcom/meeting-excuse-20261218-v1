#!/usr/bin/env python3
"""The Funniest Excuse for Missing a Meeting (make.fun bounty entry).

Writes one English sentence of at most 20 words: the funniest excuse an
employee could actually say to their boss after completely forgetting an
important meeting.
"""

import os

LINE = (
    'Honestly, I treated the meeting like a software update '
    'and kept clicking "remind me tomorrow".'
)


def write_entry(directory: str) -> None:
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


def main() -> None:
    # Gate self-check: one sentence, at most 20 words, at most 150 chars.
    assert len(LINE.split()) <= 20, "line is over 20 words"
    assert len(LINE) <= 150, "line is over 150 characters"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        write_entry(output_dir)
    elif os.path.isdir("/output"):
        write_entry("/output")
    print(LINE)


if __name__ == "__main__":
    main()
