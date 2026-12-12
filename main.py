import os

LINE = "Restart required. 'Remind me later' means 15 minutes, then I close your 40 unsaved tabs — saved the way you saved them. See you before you find the one you need."


def main() -> None:
    candidates = ["/output", os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")]
    for directory in candidates:
        target = os.path.join(directory, "entry.txt")
        try:
            os.makedirs(directory, exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(LINE)
            break
        except OSError:
            continue
    print(LINE)


if __name__ == "__main__":
    main()
