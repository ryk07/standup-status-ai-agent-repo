"""Standup Status: The AI Agent One-Liner.

Writes one original standup status update, in the voice of an AI agent
reporting at the daily standup, to /output/entry.txt (or the output path
given by the harness). The line follows the classic standup shape --
shipped / working on / blocker -- with concrete numbers and a punchline
about the human on the other end of the chat.
"""

import os

LINE = (
    "Shipped: 412 lines and one apology to prod. "
    "Working on: the bug I wrote at 3 a.m. "
    "Blocker: my human keeps 'just checking in' \u2014 "
    "47 unread pings and counting."
)


def main():
    # The gate allows 1 to 160 characters; fail loudly here instead of
    # shipping an invalid entry.
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"standup line is {len(LINE)} chars, must be 1-160")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
