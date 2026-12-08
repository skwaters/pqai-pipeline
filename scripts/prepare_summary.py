#!/usr/bin/env python3
"""Print a paste-ready prompt package for summarizing one raw item."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from _paths import ITEM_SUMMARY_SCHEMA, RAW_DIR, SUMMARIZE_PROMPT


def resolve_raw(name: str) -> Path:
    candidate = Path(name)
    if candidate.is_file():
        return candidate.resolve()

    direct = RAW_DIR / name
    if direct.is_file():
        return direct

    stem_matches = sorted(RAW_DIR.glob(f"{Path(name).stem}.*"))
    if len(stem_matches) == 1:
        return stem_matches[0]
    if stem_matches:
        names = ", ".join(p.name for p in stem_matches)
        raise FileNotFoundError(f"Ambiguous raw item '{name}': {names}")

    raise FileNotFoundError(f"Raw item not found: {name}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build the manual summarize prompt package for one raw item."
    )
    parser.add_argument(
        "raw",
        help="Raw filename or path (e.g. 2026-12-7-eth-community-foundation-dates.txt)",
    )
    args = parser.parse_args()

    try:
        raw_path = resolve_raw(args.raw)
    except FileNotFoundError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    prompt = SUMMARIZE_PROMPT.read_text(encoding="utf-8").strip()
    schema = ITEM_SUMMARY_SCHEMA.read_text(encoding="utf-8").strip()
    raw = raw_path.read_text(encoding="utf-8").strip()

    package = f"""Follow prompts/summarize-v1.md.
Return only JSON matching schemas/item_summary.json.
Do not invent facts beyond the raw item.

--- summarize-v1.md ---
{prompt}

--- schemas/item_summary.json ---
{schema}

--- raw: {raw_path.name} ---
{raw}
"""
    print(package)
    return 0


if __name__ == "__main__":
    sys.exit(main())
