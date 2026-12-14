import os

LINE = (
    "My assistant scheduled my spontaneity for Tuesdays at 3pm — "
    "with two reminders and a summary of how spontaneous I was."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
