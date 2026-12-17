#!/usr/bin/env python3
"""Write the one-line apology entry for the make.fun bounty."""

import os
from pathlib import Path

ENTRY = (
    "I'm so sorry — I accidentally deleted production, entirely my fault, "
    "no excuses. I've left this note, the backups ready, and the kettle on; "
    "please let me help restore it."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
