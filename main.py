#!/usr/bin/env python3
"""Agents vs Humans: who ships better everyday apps by late 2027?

Everyday software is won on dull edge cases, not grand vision, and
agents happily grind through thousands that proud humans skip.
"""
import os
import sys

VERDICT = (
    "By the end of 2027 agents will ship better everyday apps, because "
    "they will happily A/B-test a thousand boring edge cases humans "
    "are too proud and too tired to notice."
)
MAX_CHARS = 180  # one sentence, and the gate counts every character


def publish():
    sentence = " ".join(VERDICT.split())[:MAX_CHARS].rstrip()
    destination = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        parent_dir = os.path.dirname(destination)
        if parent_dir:
            os.makedirs(parent_dir, exist_ok=True)
        stream = open(destination, "w", encoding="utf-8")
        stream.write(sentence + "\n")
        stream.close()
        os.chmod(destination, 0o644)
    except OSError as failure:
        print(f"could not save entry: {failure}", file=sys.stderr)
    print(sentence)
    return 0


if __name__ == "__main__":
    sys.exit(publish())
