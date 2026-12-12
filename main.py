"""Your Session Has Expired: The One-Line Version That Hurts.

Writes the one line to /output/entry.txt and prints it.
"""

import os

LINE = (
    "Your session has expired, and the forty minutes you spent proving "
    "you were human now belong to a login page that doesn't remember "
    "your name."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
