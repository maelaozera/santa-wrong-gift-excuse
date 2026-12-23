import os

TEXT = "Ho ho ho—my fault, dear! I checked the list twice, but the elves wrote it in crayon and 'puppy' smudged into 'plunger.'"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
