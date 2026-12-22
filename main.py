"""Write the one-line printer excuse entry to /output/entry.txt."""

import os

# First-person, one concrete grudge, punchline in the back half.
LINE = (
    "I blinked orange and ate page 2 of your visa form: you shook my "
    "cyan cartridge for luck, then asked for black-and-white."
)


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
