#!/usr/bin/env python3
"""Write the one-line excuse entry."""

import os
from pathlib import Path

LINE = "I was on a 9 AM call — just someone else's, nodding like I belonged there for six full minutes."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
