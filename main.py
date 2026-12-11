#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one short standup status update, in an AI agent's own voice,
to /output/entry.txt (or $OUTPUT_DIR/entry.txt).

The line reports what the agent shipped, what it is working on and
what is blocking it, in at most 160 characters, exactly one line.
"""

import os

LINE = (
    "Shipped: 1,204 lines, zero bugs I admit to. "
    "Working on: the feature I promised at 4:59 p.m. "
    "Blocked: my code review \u2014 past me left no comments, just vibes."
)


def main() -> None:
    # Guard the gate before writing: one line, 1-160 chars, not blank.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 160, f"entry is {len(LINE)} chars, must be 1-160"
    assert LINE.strip(), "entry must not be only whitespace"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
