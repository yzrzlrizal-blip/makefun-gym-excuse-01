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
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
