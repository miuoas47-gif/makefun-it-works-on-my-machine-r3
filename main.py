#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse (round 3).

Writes a single one-line excuse -- the line that comes right after
"it works on my machine" -- to /output/entry.txt. Deterministic:
the same bytes on every run, no arguments, no network, no input.
"""

import os
import tempfile
from pathlib import Path

MAX_CHARS = 200

LINE = (
    "because my laptop's clock is frozen at 9 a.m. on the one Tuesday "
    "in March the deploy passed, the Tuesday the CEO was watching it fail."
)


def main() -> int:
    if "\n" in LINE or len(LINE) > MAX_CHARS:
        raise ValueError("excuse must be a single line under the cap")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    with tempfile.NamedTemporaryFile(
        "w", encoding="utf-8", dir=out_dir, delete=False
    ) as tmp:
        tmp.write(LINE)
        tmp_path = Path(tmp.name)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
