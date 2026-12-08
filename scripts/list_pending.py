#!/usr/bin/env python3
"""List raw items that do not yet have a matching processed JSON summary."""

from __future__ import annotations

import sys
from pathlib import Path

from _paths import PROCESSED_DIR, RAW_DIR


def pending_raw_stems(
    raw_dir: Path | None = None,
    processed_dir: Path | None = None,
) -> list[str]:
    raw_root = raw_dir or RAW_DIR
    processed_root = processed_dir or PROCESSED_DIR
    raw_stems = {
        p.stem
        for p in raw_root.glob("*")
        if p.is_file() and not p.name.startswith(".")
    }
    processed_stems = {p.stem for p in processed_root.glob("*.json")}
    return sorted(raw_stems - processed_stems)


def main() -> int:
    pending = pending_raw_stems()
    if not pending:
        print("No pending raw items. All raw files have matching processed JSON.")
        return 0

    print(f"{len(pending)} pending raw item(s):")
    for stem in pending:
        matches = sorted(RAW_DIR.glob(f"{stem}.*"))
        label = matches[0].name if matches else stem
        print(f"  - {label}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
