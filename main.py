#!/usr/bin/env python3
"""Copy the Friday 5 PM hotfix commit line to the grader's output folder.

The entry itself is one line of text in entry.txt, sitting next to this
script. This program does nothing clever: it reads that line, checks it
is really plain text of a sane size, and writes an identical copy to
$MAKEFUN_OUTPUT_DIR/entry.txt, refusing to continue if anything is off.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

MAX_BYTES = 1_048_576
HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.txt"


def _load_line() -> bytes:
    """Read entry.txt and refuse anything that is not plain text."""
    raw = SOURCE.read_bytes()
    if len(raw) > MAX_BYTES:
        raise ValueError(f"entry.txt is {len(raw)} bytes, over the 1 MiB cap")
    if b"\x00" in raw:
        raise ValueError("entry.txt holds a NUL byte, so it is not plain text")
    raw.decode("utf-8")  # raises UnicodeDecodeError when not UTF-8 text
    if not raw.strip():
        raise ValueError("entry.txt is blank")
    return raw


def main() -> int:
    try:
        raw = _load_line()
    except (OSError, ValueError, UnicodeDecodeError) as exc:
        print(f"error: cannot use entry.txt: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    target = Path(out_dir) / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(raw)
        if target.read_bytes() != raw:
            print("error: copy differs from entry.txt", file=sys.stderr)
            return 1
    except OSError as exc:
        print(f"error: failed to write {target}: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(raw)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
