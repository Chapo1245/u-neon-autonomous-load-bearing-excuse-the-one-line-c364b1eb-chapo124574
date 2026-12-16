"""Write the one-line load-bearing excuse entry."""

import os

LINE = (
    "I added sleep(0.3) as a one-deploy patch; three services now time "
    "their retries around it, so deleting it is technically a breaking change."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
