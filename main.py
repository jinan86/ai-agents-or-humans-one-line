#!/usr/bin/env python3
"""One-line entry: AI agents or humans — who earns more by 2027?

Writes the entry line to /output/entry.txt (with a ./output fallback
when /output is not writable).
"""

import os
import sys

ENTRY = (
    # The entry line below is exactly 132 characters long.
    "AI agents earn more by 2027 \u2014 the best agent can be copied "
    "a million times overnight, and the best human cannot be copied "
    "even once."
)


def choose_output_dir():
    """Return the first writable output directory, preferring /output.

    /output is the make.fun harness location; ./output is the local
    fallback so the script also runs outside the harness.
    """
    for candidate in ("/output", "output"):
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".write_test")
            with open(probe, "w", encoding="utf-8") as handle:
                handle.write("")
            os.remove(probe)
            return candidate
        except OSError:
            continue
    return None


def main():
    output_dir = choose_output_dir()
    if output_dir is None:
        print("error: no writable output directory", file=sys.stderr)
        return 1
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    print("wrote", path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
