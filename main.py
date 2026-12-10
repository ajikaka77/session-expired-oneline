#!/usr/bin/env python3
"""Entry for make.fun competition "Your Session HasExpired: The One-Line Version That Hurts".

Writes exactly one line (at most 199 characters) to /output/entry.txt,
or to $MAKEFUN_OUTPUT_DIR/entry.txt if that environment variable is set.
Stdlib only, deterministic, no network.
"""

import os
from pathlib import Path

# Comic angle: unsaved work is already lost when the session expires,
# and re-login is framed as a chance to lose it a second time.
LINE = (
    "Your session has expired. Your unsaved work died with it. "
    "Please log in again - we'd hate for you to lose it only once."
)


def main() -> None:
    assert len(LINE) <= 199, f"line too long: {len(LINE)} chars"
    assert "\n" not in LINE and "\r" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    tmp_path = output_dir / ".entry.txt.tmp"
    tmp_path.write_text(LINE + "\n", encoding="utf-8")
    os.replace(tmp_path, output_dir / "entry.txt")


if __name__ == "__main__":
    main()
