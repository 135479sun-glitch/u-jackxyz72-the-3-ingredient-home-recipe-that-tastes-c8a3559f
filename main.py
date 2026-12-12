#!/usr/bin/env python3
"""Write the one-line recipe entry for make.fun.

Stdlib only. Writes exactly one line (no trailing newline) to
$MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt when unset.
"""

import os
import stat
from pathlib import Path

LINE = (
    "Crisp-caper butter spaghetti: fry 3 tbsp capers in 75g foaming butter "
    "2 minutes till they bloom crisp, toss with 320g spaghetti\u2014glossy, "
    "briny, shattering pops."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if LINE != LINE.strip() or not LINE.strip():
        raise ValueError("entry must not be blank or padded with whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in LINE):
        raise ValueError("entry must not contain control characters")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"

    data = LINE.encode("utf-8")
    target.write_bytes(data)
    os.chmod(target, 0o644)

    # Verify what actually landed on disk.
    written = target.read_bytes()
    if written != data:
        raise RuntimeError("entry.txt bytes do not match the intended line")
    mode = stat.S_IMODE(target.stat().st_mode)
    if mode != 0o644:
        raise RuntimeError(f"entry.txt mode is {oct(mode)}, expected 0o644")


if __name__ == "__main__":
    main()
