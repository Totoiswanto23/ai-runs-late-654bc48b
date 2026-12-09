#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late — writes the funniest one-line
excuse an AI assistant can give for being late to work.

Gate: /output/entry.txt, UTF-8, 1-140 characters, exactly one line.
"""

import os
import sys

ENTRY = (
    "My morning standup invited my yesterday self, "
    "and he declined on my behalf."
)


def main() -> int:
    # The joke: the assistant's own calendar invited a past version of
    # itself, and that past self declined — so the assistant was never
    # going to make it. Machine logic turned into a reason for lateness.
    # Gate check: length must be 1-140 characters.
    if not 1 <= len(ENTRY) <= 140:
        print(f"gate failed: entry is {len(ENTRY)} characters, must be 1-140", file=sys.stderr)
        return 1
    # Gate check: exactly one sentence (one period, at the end).
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        print("gate failed: entry must be exactly one sentence", file=sys.stderr)
        return 1
    # Gate check: single line, no newline inside.
    if "\n" in ENTRY:
        print("gate failed: entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)  # no trailing newline, on purpose
    print(f"wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
