"""Write the cat's one-line resignation letter to /output/entry.txt."""

import os

LINE = (
    "Dear Management, I resign: you moved my 6 a.m. breakfast to 6:04, "
    "called it 'close enough,' and frankly, I have standards. — The Cat"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
