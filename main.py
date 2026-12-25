#!/usr/bin/env python3
"""Write the phone's final line to /output/entry.txt."""

import os

LINE = "Screen's dimming, so quickly: 47 tabs open, and somehow I'm the slow one."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
