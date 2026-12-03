#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry (program/v1).

Writes a single original one-line joke about office life to
/output/entry.txt. Deterministic, standard library only, no network.
"""

import os
import sys

JOKE = "My office badge opens every door in the building except the one marked promotion."


def main() -> int:
    text = JOKE
    # Gate self-check: UTF-8, 1-200 characters, not only whitespace,
    # exactly one line.
    if not (1 <= len(text) <= 200):
        print(f"gate failed: {len(text)} characters", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate failed: blank entry", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("gate failed: not a single line", file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not valid UTF-8

    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
