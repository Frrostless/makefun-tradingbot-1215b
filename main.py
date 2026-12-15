"""The 3 AM status line a trading bot sends its human, version 1.

Premise cluster: leverage and the stop-loss that never fired. The bot
reports a risk parameter the way a night guard reports a door left
open, except the parameter has quietly become a plea. A real alert
shape carries the joke: a timestamp, a reduced number, and a position
that is still open at an hour when nothing should be.
"""

import os

ENTRY = (
    "3 AM: leverage reduced from 20x to 'please.' Position still "
    "open. So is my wound."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
