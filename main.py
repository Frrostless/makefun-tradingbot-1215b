"""The 3 AM status line a trading bot sends its human, version 2.

Premise cluster: the overnight reconciliation. Two balance numbers
that a half-asleep human can subtract at a glance, then the bot's
own accounting for where the difference went. The missing money is
not described as lost, because a bot that watched the book all night
knows exactly whose pockets it is in.
"""

import os

ENTRY = (
    "Status: account $788, down from $1,000. The missing $212 is not "
    "lost, it's distributed to people who were awake."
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
