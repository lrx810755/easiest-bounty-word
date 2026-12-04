"""The Easiest Bounty in the World — a single word.

The program writes the entry word to entry.txt with no trailing newline.
"""

import os
from pathlib import Path

ENTRY = "Defenestration"
# 14 characters; the brief allows 1-280.


def write_entry() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry()
