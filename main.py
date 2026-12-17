#!/usr/bin/env python3
"""Deliver the finished artwork to the output directory."""

import os
import shutil
from pathlib import Path


def main() -> None:
    # The artwork ships beside this script, wherever the repo is checked out.
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        raise SystemExit(f"entry.png not found next to main.py: {source}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")).expanduser()
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    print(f"Wrote {destination}")


if __name__ == "__main__":
    main()
