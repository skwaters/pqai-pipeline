#!/usr/bin/env python3
"""Validate all processed JSON files against schemas/item_summary.json."""

from __future__ import annotations

import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

from _paths import ITEM_SUMMARY_SCHEMA, PROCESSED_DIR


def load_schema() -> dict:
    with ITEM_SUMMARY_SCHEMA.open(encoding="utf-8") as f:
        return json.load(f)


def validate_file(path: Path, validator: Draft202012Validator) -> list[str]:
    errors: list[str] = []
    try:
        with path.open(encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as exc:
        return [f"{path.name}: invalid JSON ({exc})"]

    for error in sorted(validator.iter_errors(data), key=lambda e: list(e.path)):
        location = ".".join(str(p) for p in error.path) or "(root)"
        errors.append(f"{path.name}: {location}: {error.message}")
    return errors


def main() -> int:
    if not PROCESSED_DIR.is_dir():
        print(f"Missing processed directory: {PROCESSED_DIR}", file=sys.stderr)
        return 1

    files = sorted(PROCESSED_DIR.glob("*.json"))
    if not files:
        print("No processed JSON files found.")
        return 0

    validator = Draft202012Validator(load_schema())
    all_errors: list[str] = []
    for path in files:
        all_errors.extend(validate_file(path, validator))

    if all_errors:
        print("Validation failed:")
        for err in all_errors:
            print(f"  - {err}")
        return 1

    print(f"OK: {len(files)} processed item(s) match {ITEM_SUMMARY_SCHEMA.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
