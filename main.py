#!/usr/bin/env python3
"""You Drew This Island — entry for The Hundred-Play Pitch Jam.

Writes one four-line game pitch to /output/entry.txt.
Deterministic: the same pitch on every run. Python 3 stdlib only,
no network, no input files.
"""

import os

PITCH = """Name: You Drew This Island
Hook: You sketch an island from contradictory explorer reports, then wash up on the island you just drew, so every coastline you invent becomes the ground you must survive on.
Core loop: In the first 30 seconds you read one explorer's claim, draw that river or ridge with your finger, and watch it become real terrain with a village asking for help.
Why replay: Every run deals a new hand of reports, so the island's shape, villages, and disasters are never the same, and your last map washes up in a bottle at the start of your next run, so your old islands haunt your new ones.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
