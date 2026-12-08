from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import validate_processed as vp


def test_validate_processed_main_ok_on_repo_data(repo_root: Path) -> None:
    result = subprocess.run(
        [sys.executable, str(repo_root / "scripts" / "validate_processed.py")],
        cwd=repo_root,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0
    assert "OK:" in result.stdout


def test_validate_processed_main_fails_on_bad_item(
    tmp_path: Path, monkeypatch, repo_root: Path
) -> None:
    processed = tmp_path / "processed"
    processed.mkdir()
    bad = {
        "title": "Bad",
        "source": "https://example.com",
        "date": "2026-12-08",
        "summary": "bad score",
        "relevance_score": 99,
        "key_claims": ["c"],
        "tags": ["t"],
        "open_questions": ["q"],
    }
    (processed / "bad.json").write_text(json.dumps(bad), encoding="utf-8")

    monkeypatch.setattr(vp, "PROCESSED_DIR", processed)
    monkeypatch.setattr(
        vp, "ITEM_SUMMARY_SCHEMA", repo_root / "schemas" / "item_summary.json"
    )
    assert vp.main() == 1
