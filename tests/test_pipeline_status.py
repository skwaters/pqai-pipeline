from __future__ import annotations

from pathlib import Path

from pipeline_status import count_files, count_sources


def test_count_sources_reads_yaml_list(tmp_path: Path) -> None:
    sources = tmp_path / "sources.yaml"
    sources.write_text(
        "sources:\n  - name: a\n    type: x\n  - name: b\n    type: web\n",
        encoding="utf-8",
    )
    assert count_sources(sources) == 2


def test_count_files_ignores_hidden(tmp_path: Path) -> None:
    (tmp_path / "keep.md").write_text("x", encoding="utf-8")
    (tmp_path / ".skip").write_text("x", encoding="utf-8")
    assert count_files(tmp_path, "*.md") == 1
    assert count_files(tmp_path, "*") == 1
