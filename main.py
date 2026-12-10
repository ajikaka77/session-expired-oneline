#!/usr/bin/env python3
"""Write the one-line session-expired entry to the output file."""
import os
from pathlib import Path

LINE = "Your session has expired. Your unsaved work died with it. Please log in again - we'd hate for you to lose it only once."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
