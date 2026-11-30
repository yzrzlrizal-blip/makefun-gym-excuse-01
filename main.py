#!/usr/bin/env python3
"""The Funniest Gym Excuse — make.fun bounty u-ronigrv-the-funniest-gym-excuse-59c7324c.

Writes a single line — the funniest excuse for skipping the gym today —
to /output/entry.txt (1-200 UTF-8 characters, as the gate requires).
"""

import os

EXCUSE = (
    "Skipping the gym today - my smartwatch just congratulated me on 47 steps, "
    "and I don't want to crush its confidence by actually exercising."
)


def main() -> None:
    # Gate self-check: /output/entry.txt must be UTF-8 text of 1-200
    # characters, not only white space, on a single line.
    text = EXCUSE.strip()
    assert text and len(text) <= 200, "excuse must be 1-200 characters"
    assert "\n" not in text, "excuse must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"{text} ({len(text)} chars)")


if __name__ == "__main__":
    main()
