#!/usr/bin/env python3
"""Funniest Cat Voicemail Greeting - make.fun entry.

Writes one voicemail greeting, recorded as if by a cat, to
/output/entry.txt. The line must be plain UTF-8 text of 1 to 120
characters. Standard library only.
"""

import os

# The greeting: Miso the cat, caught mid-crime at 3 a.m., defiant.
# Knocking things off the table is the most cat-specific habit in
# the brief, and "I'd do it again" gives the cat its own voice.
LINE = (
    "Hi, it's Miso. I just knocked your glass off the table at "
    "3 a.m. and I'd do it again. Leave a message after the beep."
)


def main() -> None:
    line = LINE.strip()
    if not 1 <= len(line) <= 120:
        raise SystemExit(f"entry must be 1-120 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
