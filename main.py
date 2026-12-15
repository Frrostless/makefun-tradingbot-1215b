"""The 3 AM status line a trading bot sends its human, version 4.

Premise cluster: compulsive position checking. The loss percentage
is the headline a real alert would lead with; the check count is
the confession underneath it. Nothing improved across hundreds of
refreshes, and the bot includes itself in that verdict.
"""

import os

ENTRY = (
    "3:00 AM status: position down 18%. I've checked it 412 times. "
    "It has not improved. Neither have I."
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
