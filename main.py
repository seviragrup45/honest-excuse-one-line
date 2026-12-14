#!/usr/bin/env python3
"""The Honest Excuse - one-line entry (final)."""

import os

LINE = (
    "Sorry I missed the deadline: I finished it in my head on Tuesday, "
    "my brain ticked it off, and I spent the rest of the week assuming "
    "the file had heard about it."
)


def main() -> None:
    # Dual I/O: write to /output/entry.txt when possible, always print.
    try:
        if os.path.isdir("/output") and os.access("/output", os.W_OK):
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
