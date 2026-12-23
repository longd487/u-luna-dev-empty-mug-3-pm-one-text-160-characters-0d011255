import os

TEXT = (
    "hi, it's your mug. 3 meetings, one existential crisis, and now i'm "
    "empty and you're fading. refill me and i'll pretend the 4pm call "
    "is a good idea."
)
assert len(TEXT) <= 160


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
