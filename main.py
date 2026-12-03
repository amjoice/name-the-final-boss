"""Name the Final Boss entry.

Writes one original final-boss name to /output/entry.txt.
Gate: UTF-8 text, 1 to 60 characters, not only white space.
The name is three words and nothing else.
"""

import os
from pathlib import Path

BOSS_NAME = "Mother of Teeth"


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_file = output_dir / "entry.txt"
    entry_file.write_text(BOSS_NAME, encoding="utf-8")
    os.chmod(entry_file, 0o644)


if __name__ == "__main__":
    main()
