"""Entry program for the Name the Final Boss bounty.

Emits a single invented boss name as UTF-8 text into entry.txt
inside the output directory. The gate accepts 1 to 60 characters
and rejects whitespace-only text; the chosen name is three words.
"""

import os
from pathlib import Path

BOSS_NAME = "Mother of Teeth"


def main() -> None:
    target_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    destination = Path(target_dir).joinpath("entry.txt")
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(BOSS_NAME)
    destination.chmod(0o644)


if __name__ == "__main__":
    main()
