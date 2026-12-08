from __future__ import annotations

import json
from pathlib import Path

from jsonschema import Draft202012Validator

from validate_processed import load_schema, validate_file


def test_real_processed_item_matches_schema(valid_processed_item: Path) -> None:
    validator = Draft202012Validator(load_schema())
    assert validate_file(valid_processed_item, validator) == []


def test_invalid_relevance_score_fails_schema(repo_root: Path) -> None:
    fixture = repo_root / "tests" / "fixtures" / "invalid_item_summary.json"
    validator = Draft202012Validator(load_schema())
    errors = validate_file(fixture, validator)
    assert errors
    assert any("relevance_score" in err for err in errors)


def test_schema_rejects_missing_required_field() -> None:
    schema = load_schema()
    validator = Draft202012Validator(schema)
    payload = {
        "title": "Incomplete",
        "source": "https://example.com",
        "date": "2026-12-08",
        "summary": "Missing several required arrays and score.",
    }
    errors = sorted(validator.iter_errors(payload), key=lambda e: list(e.path))
    assert errors
