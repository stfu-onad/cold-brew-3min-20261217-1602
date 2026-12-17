"""Write the cold brew concentrate recipe entry."""

import os

TEXT = (
    "3-min prep: 80g coarse coffee (sea-salt) + 640g filtered water (1:8), "
    "stir 30s, cover jar, steep 14h fridge, filter twice, dilute 1:2. "
    "Secret: pinch salt; never squeeze grounds."
)


def main():
    assert 1 <= len(TEXT) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
