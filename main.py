"""make.fun entry: The Easiest Bounty in the World.

Writes the entry line to entry.txt.
"""

import os
from pathlib import Path

# The one word: 14 characters, within the 1-280 character limit.
# Verified run: entry.txt is exactly 14 bytes, no trailing newline.
LINE = 'Defenestration'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
