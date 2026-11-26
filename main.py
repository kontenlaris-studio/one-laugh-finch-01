#!/usr/bin/env python3
"""One Line, One Laugh — make.fun entry.

The line: a GPS that has given up on its driver personally.
Fourteen recalculations is the point where patience ends — the device
stops navigating and starts negotiating, and the negotiation is "stay".
"""

import os

LINE = 'My GPS recalculated 14 times, sighed, and finally said "you know what, just stay there."'


def main() -> None:
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
