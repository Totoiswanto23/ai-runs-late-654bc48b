#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late — writes the funniest one-line
excuse an AI assistant can give for being late to work.

Gate: /output/entry.txt, UTF-8, 1-140 characters, exactly one line.
Validated by validateEntry() before anything is written.
"""

import os
import sys

ENTRY = (
    "My morning standup invited my yesterday self, "
    "and he declined on my behalf."
)

MIN_CHARS = 1
MAX_CHARS = 140


# The gate: one sentence, 1-140 chars, no newlines.
def validateEntry(entry: str) -> str | None:
    """Return an error message when the entry breaks the gate, else None."""
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        return f"gate failed: entry is {len(entry)} characters, must be {MIN_CHARS}-{MAX_CHARS}"
    if entry.count(".") != 1 or not entry.endswith("."):
        return "gate failed: entry must be exactly one sentence"
    if "\n" in entry:
        return "gate failed: entry must be a single line"
    return None


def main() -> int:
    # The joke: the assistant's own calendar invited a past version of
    # itself, and that past self declined — so the assistant was never
    # going to make it. Machine logic turned into a reason for lateness.
    error = validateEntry(ENTRY)
    if error is not None:
        print(error, file=sys.stderr)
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
