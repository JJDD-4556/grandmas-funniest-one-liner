import os
from pathlib import Path

LINE = (
    "Hi dear, Grandpa fixed the Wi-Fi by unplugging the fridge. "
    "Internet is back. Milk is warm. Love, Grandma"
)


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
