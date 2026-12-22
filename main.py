"""The Christmas tree's complaint, spoken on Christmas morning.

One line, at most 200 characters: the tree has held the lights, a
crooked star and a glass pickle ornament since December 1st, survived
the cat twice on a single bowl of water nobody refilled -- and this
morning, Santa got the credit.
"""

import os

LINE = (
    "Since December 1st I've held your lights, a crooked star and a "
    "glass pickle, survived the cat twice, and nobody refilled my "
    "water — and this morning Santa got the credit."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
