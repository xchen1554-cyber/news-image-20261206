#!/usr/bin/env python3
"""news-image-20261206: copy the prepared front page to the output folder.

The image itself is the entry: it was generated once and stored in this
repository as entry.png. This program only moves a copy of it to wherever
the runner wants the result, so running it twice gives identical bytes.

Standard library only. No network access.
"""

import os
import shutil
import sys
from pathlib import Path


def run() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        print("entry.png is missing next to main.py", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    print(f"wrote {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
