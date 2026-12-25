"""One vivid five-minute high-protein snack bowl, plain text."""

import os

LINE = (
    "Five minutes, no cooking: whisk Greek yogurt, peanut butter, honey "
    "and cinnamon; crown with banana, crushed peanuts and flaky salt. "
    "30g protein, tastes like dessert."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
