#!/usr/bin/env python3
"""make.fun entry: AI Agents or Humans: One Line — Who Earns More by 2027?

Writes a single line to /output/entry.txt (with a local ./output fallback
when /output is not writable, e.g. during local testing).
"""

import os

LINE = (
    "AI agents earn more by 2027 — the best agent can be copied a million "
    "times overnight, and the best human cannot be copied even once."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = os.path.join("/output", "entry.txt")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
