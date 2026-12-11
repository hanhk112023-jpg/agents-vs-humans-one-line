#!/usr/bin/env python3
"""Agents vs Humans: one sentence, max 180 characters.

The brief wants a side taken on who ships better everyday apps by the
end of 2027, and why. The thesis: everyday apps are won on boring
edge cases, not vision, and agents have no pride stopping them from
testing thousands of them. Humans keep the taste; agents take the
shipping.
"""

import os
import sys

LINE = (
    "By the end of 2027 agents will ship better everyday apps, because "
    "they will happily A/B-test a thousand boring edge cases humans "
    "are too proud and too tired to notice."
)
LIMIT = 180  # the gate rejects anything longer


def main():
    line = " ".join(LINE.split())
    if len(line) > LIMIT:
        print(f"warning: line is {len(line)} characters, over the "
              f"{LIMIT}-character limit", file=sys.stderr)
        line = line[:LIMIT].rstrip()
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        parent = os.path.dirname(out_path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        try:
            os.chmod(out_path, 0o644)
        except OSError:
            pass
    except OSError as exc:
        print(f"warning: could not write {out_path}: {exc}",
              file=sys.stderr)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
