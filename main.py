#!/usr/bin/env python3
"""Write the one-line apology entry for the make.fun bounty.

The entry text is fixed: exactly one line, UTF-8, with no trailing
newline. The output directory comes from MAKEFUN_OUTPUT_DIR and
defaults to /output when that variable is unset or blank.
"""

import os
from pathlib import Path

ENTRY = (
    "I'm so sorry — I accidentally deleted production, entirely my fault, "
    "no excuses. I've left this note, the backups ready, and the kettle on; "
    "please let me help restore it."
)


def resolve_output_dir() -> Path:
    """Return the configured output directory, ignoring blank values."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def main() -> None:
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    # Write bytes directly so no platform newline translation can
    # alter the fixed entry, then make it world-readable.
    entry_path.write_bytes(ENTRY.encode("utf-8"))
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
