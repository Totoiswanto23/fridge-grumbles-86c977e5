"""Write what the fridge grumbles at 2 AM.

The bounty caps the complaint at 139 characters on a single line; the
program validates both limits before writing ``entry.txt``.
"""

import os
from pathlib import Path

MAX_CHARS = 139

ENTRY = (
    "It's 2 a.m. and you've opened me four times for inspiration; "
    "the March soup hasn't changed, but my opinion of you has."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
