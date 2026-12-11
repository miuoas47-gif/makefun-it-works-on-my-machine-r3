#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse (round 3).

Writes a single one-line excuse -- the line that comes right after
"it works on my machine" -- to /output/entry.txt. Deterministic:
the same bytes on every run, no arguments, no network, no input.
"""

import os
from pathlib import Path

LINE = (
    "because my laptop's clock is stuck on the one Tuesday in March "
    "the deploy actually worked, and the CEO was watching at 9 a.m. "
    "when it didn't."
)


def main() -> int:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
