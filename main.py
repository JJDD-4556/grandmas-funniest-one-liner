"""Entry for make.fun "Grandma's Funniest One-Liner".

Writes one funny one-line text a grandma would send (at most 120
characters) to the output file the harness reads.
"""

import os
from pathlib import Path

LINE = (
    "Hi dear, Grandpa fixed the Wi-Fi by unplugging the fridge. "
    "Internet is back. Milk is warm. Love, Grandma"
)


def write_entry(output: Path) -> None:
    """Write the entry line to ``output``, creating parent dirs."""
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


def resolve_output_path() -> Path:
    """Return the output path, falling back if OUTPUT_PATH is blank."""
    configured = os.environ.get("OUTPUT_PATH", "").strip()
    return Path(configured) if configured else Path("/output/entry.txt")


def main() -> None:
    write_entry(resolve_output_path())


if __name__ == "__main__":
    main()
