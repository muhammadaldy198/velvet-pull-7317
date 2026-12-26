"""Write the one-line recipe entry to /output/entry.txt."""

import os

TEXT = (
    "Microwave 125g mozzarella with tomato 90 seconds until it pulls "
    "in long strands over cottage cheese: 33g protein, cheese pull "
    "in a bowl."
)


def main():
    assert 1 <= len(TEXT) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
