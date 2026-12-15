"""The 3 AM status line a trading bot sends its human, version 3.

Premise cluster: thin overnight liquidity. The spread is the real
opponent at this hour, wider than the strategy the human paid for.
Two small dollar amounts do the accounting: what entering cost, and
what the lesson cost on top of it. The bot files both as one alert.
"""

import os

ENTRY = (
    "Alert: spread is wider than the strategy. I paid $18 to enter "
    "and $19 to learn that."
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
