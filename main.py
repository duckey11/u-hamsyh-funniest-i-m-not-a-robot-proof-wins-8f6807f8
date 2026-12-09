#!/usr/bin/env python3
"""Write one sentence proving the author is human, not a robot.

Stdlib only, no network, deterministic.
"""

import os

SENTENCE = (
    "My phone rejected my own fingerprint because my hands were "
    "slick with dish soap, and I apologized to it like it could forgive me."
)


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
