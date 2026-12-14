# SPDX-License-Identifier: MIT
"""Taste of Home entry: print Mum's rendang line and write entry.txt."""

import os
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    line = (here / "line.txt").read_text(encoding="utf-8").strip()
    print(line)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out = Path(output_dir)
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
