#!/usr/bin/env python3
"""One line of advice for someone starting over.

Writes a single line of advice to /output/entry.txt. The line is chosen
to be something a person beginning again can act on the very same day:
call one person, say the plan out loud, and let the fresh start become
real because someone else now knows about it.
"""

import os

LINE = (
    "Call one person today and say out loud what you want next "
    "\u2014 starting over gets easier once someone else knows."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
