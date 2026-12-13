"""Write one Yelp-style review in the voice of a video game character."""

import os

REVIEW = (
    "★☆☆☆☆ Fourteen deaths clutching 99 potions 'for the final boss,' and he "
    "skipped my death cutscene for loot — I'm not his hero, I'm inventory "
    "with a health bar."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()
