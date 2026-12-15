"""The 3 AM status line a trading bot sends its human, champion.

Premise cluster: the loss that stayed long enough to get a name.
The alert opens the way a real overnight ping opens, with the time
and the holding decision, then admits the position has become a
household member. One small fresh percentage keeps it a status
report instead of a eulogy: Kevin is still moving, just downward.
"""

import os

ENTRY = (
    "03:00 \u2014 Holding. Loss is now old enough that I've named it. "
    "Kevin is down another 2%."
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
