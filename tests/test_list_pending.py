from __future__ import annotations

from pathlib import Path

from list_pending import pending_raw_stems


def test_pending_raw_stems_detects_unprocessed(tmp_path: Path) -> None:
    raw_dir = tmp_path / "raw"
    processed_dir = tmp_path / "processed"
    raw_dir.mkdir()
    processed_dir.mkdir()

    (raw_dir / "alpha.txt").write_text("a", encoding="utf-8")
    (raw_dir / "beta.txt").write_text("b", encoding="utf-8")
    (processed_dir / "alpha.json").write_text("{}", encoding="utf-8")

    assert pending_raw_stems(raw_dir, processed_dir) == ["beta"]


def test_pending_raw_stems_empty_when_caught_up(tmp_path: Path) -> None:
    raw_dir = tmp_path / "raw"
    processed_dir = tmp_path / "processed"
    raw_dir.mkdir()
    processed_dir.mkdir()

    (raw_dir / "alpha.txt").write_text("a", encoding="utf-8")
    (processed_dir / "alpha.json").write_text("{}", encoding="utf-8")

    assert pending_raw_stems(raw_dir, processed_dir) == []
