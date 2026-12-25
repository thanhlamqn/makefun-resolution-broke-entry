"""The Resolution I Already Broke: one funny line to /output/entry.txt."""

import os

# Polished: the confession lands on the cake, not the calendar.
LINE = (
    "I swore off sugar all January, then broke it at 12:04 a.m. "
    "licking 'Happy New Year' off the frosting, letter by letter."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
