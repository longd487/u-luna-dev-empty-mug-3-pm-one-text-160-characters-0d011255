import os

TEXT = (
    "we had a deal: you fill me, i keep you employable. it's 3pm, "
    "i'm empty, and your personality is buffering. refill me before "
    "you reply-all."
)
assert len(TEXT) <= 160, f"text is {len(TEXT)} chars, limit is 160"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
