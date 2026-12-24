"""The Baby Monitor Divorce: a router excuse in one line."""

import os

ENTRY = (
    "My 2.4GHz band met your neighbor's baby monitor at 21:17, "
    "they started screaming over each other, and your call chose the divorce."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
