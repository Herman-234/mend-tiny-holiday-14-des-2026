#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the one-line tiny-holiday entry to entry.txt.

Gate (kit RULES.txt): UTF-8 text of 1 to 140 characters, not only
white space, at /output/entry.txt.
"""

import os
from pathlib import Path

LINE = (
    "Mend-It Monday: sew one loose button, glue one cracked mug, "
    "and forgive one small grudge \u2014 today, everything broken "
    "gets one kind repair."
)
LIMIT = 140


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("./output")


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert LINE.strip(), "entry must not be only white space"
    assert 1 <= len(LINE) <= LIMIT, f"entry is {len(LINE)} chars, limit {LIMIT}"
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {out / 'entry.txt'} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
