#!/usr/bin/env python3
"""Print a short status summary of the PQAI pipeline."""

from __future__ import annotations

import sys
from pathlib import Path

import yaml
from _paths import DIGESTS_DIR, PROCESSED_DIR, RAW_DIR, SOURCES
from list_pending import pending_raw_stems


def count_sources(sources_path: Path | None = None) -> int:
    path = sources_path or SOURCES
    if not path.is_file():
        return 0
    with path.open(encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
    sources = data.get("sources", [])
    return len(sources) if isinstance(sources, list) else 0


def count_files(directory: Path, pattern: str) -> int:
    if not directory.is_dir():
        return 0
    return len(
        [
            p
            for p in directory.glob(pattern)
            if p.is_file() and not p.name.startswith(".")
        ]
    )


def main() -> int:
    raw = count_files(RAW_DIR, "*")
    processed = count_files(PROCESSED_DIR, "*.json")
    digests = count_files(DIGESTS_DIR, "*.md")
    pending = len(pending_raw_stems())
    sources = count_sources()

    print("PQAI pipeline status")
    print(f"  sources:    {sources}")
    print(f"  raw:        {raw}")
    print(f"  processed:  {processed}")
    print(f"  digests:    {digests}")
    print(f"  pending:    {pending}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
