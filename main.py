#!/usr/bin/env python3
"""Validate and emit the Text From Dad entry.

Bounty: Text From Dad
Slug: u-ikancesi-text-from-dad-3289d175
Rules enforced: exactly one non-empty line, at most 160 characters.
Output: $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt),
verified by reading the written file back.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 160
SOURCE = Path(__file__).resolve().parent / "entry.txt"


def load_entry(path: Path) -> str:
    """Return the entry text, rejecting anything outside the rules."""
    text = path.read_text(encoding="utf-8")
    core = text[:-1] if text.endswith("\n") else text
    if "\n" in core or "\r" in core:
        raise ValueError("entry.txt must contain exactly one line")
    if not core.strip():
        raise ValueError("entry.txt must not be empty")
    if len(core) > MAX_CHARS:
        raise ValueError(f"entry.txt is {len(core)} chars, max is {MAX_CHARS}")
    if not core.endswith("- Dad"):
        raise ValueError('entry.txt must end with the "- Dad" sign-off')
    return core


def main() -> int:
    entry = load_entry(SOURCE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(entry + "\n", encoding="utf-8")
    if load_entry(out_path) != entry:
        raise RuntimeError("readback mismatch after writing output")
    print(f"OK: {len(entry)}/{MAX_CHARS} chars, 1 line -> {out_path}")
    print(entry)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
