import os

LINE = (
    "My assistant scheduled my spontaneity for Tuesdays at 3pm — "
    "with two reminders and a summary of how spontaneous I was."
)


# Reviser note: the joke lands because the calendar wins over the impulse,
# so I guard the one-line shape here instead of trusting it by eye.
def _assert_one_line(text: str) -> None:
    if "\n" in text or not 1 <= len(text) <= 140 or not text.strip():
        raise ValueError("entry must be one non-blank line of 1-140 characters")


def main() -> None:
    _assert_one_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
