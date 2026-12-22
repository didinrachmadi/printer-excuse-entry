#!/usr/bin/env python3
"""Write this printer's one-line excuse to the grader's output path.

The entry is exactly one line of English, at most 160 characters, in
the printer's own first-person voice. No title, no wrapping quotes,
no explanation after it.
"""

import os

LINE = (
    "I printed 16 pages flawlessly, then smelled your deadline, "
    "ate your signature page, and blamed cyan—'empty' since "
    "March, alive in every test page."
)


def main():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
