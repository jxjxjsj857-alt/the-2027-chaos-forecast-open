#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — one-line forecast of the 2027 economic crisis.

Writes exactly one line (137 characters) to /output/entry.txt.
Deterministic: no input, no network, no randomness, no clock.
"""

import os

FORECAST = (
    "In 2027 your landlord texts 'rent up 40%' the same morning the bank "
    "freezes your card and the job board shows 400 applicants per listing."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORECAST + "\n")


if __name__ == "__main__":
    main()
