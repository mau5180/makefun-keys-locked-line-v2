"""After ten years of being dropped in the fruit bowl, we have """

ENTRY = 'After ten years of being dropped in the fruit bowl, we have unionised, and the front door is our first picket line.'


def main() -> None:
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
