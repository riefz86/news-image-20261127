#!/usr/bin/env python3
"""Copy the finished front page to the grader's output directory.

The image itself (entry.png) was composed during the build: a newspaper
front page summing up Friday 27 November 2026's world news, with the date
in the masthead and six verified stories of that day. This program only
places those exact bytes at /output/entry.png, so every run is identical.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUTPUT_DIR / "entry.png"
    shutil.copyfile(SOURCE, target)
    if target.stat().st_size != SOURCE.stat().st_size:
        raise SystemExit("entry.png copy is incomplete")
    print(f"wrote {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
