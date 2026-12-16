"""Write the one-liner entry to /output/entry.txt.

The line below was selected from 24 candidates by pairwise comparison:
concrete numbers up front, the reversal saved for the final words.
"""

import os
from pathlib import Path

LINE = (
    "I muted the family group chat for 8 hours in 2022 and have attended "
    "three birthdays and a wedding entirely by accident."
)


def main() -> None:
    target = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE, encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
