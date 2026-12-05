#!/usr/bin/env python3
"""Indonesia in One Line — writes a single promotional line to /output/entry.txt.

Stdlib only. The line is fixed: one concrete scene (dawn on Mount Bromo)
with sensory detail a first-time reader can see, taste and stand in,
plus a direct booking nudge. Gate assertions enforce the scorer's rules:
UTF-8 text, 1-280 characters, a single line, not only whitespace.
"""

import os

LINE = (
    "Dawn on Mount Bromo: volcanic ash crunching under your boots, "
    "a sea of clouds boiling below, kopi tubruk steaming in your hands. "
    "Indonesia is one flight away \u2014 book it."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line length {len(LINE)} out of range"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
