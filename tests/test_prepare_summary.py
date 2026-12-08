from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def test_prepare_summary_package_includes_prompt_schema_and_raw(
    repo_root: Path, raw_item: Path
) -> None:
    result = subprocess.run(
        [sys.executable, str(repo_root / "scripts" / "prepare_summary.py"), str(raw_item)],
        cwd=repo_root,
        capture_output=True,
        text=True,
        check=True,
    )
    output = result.stdout
    assert "Follow prompts/summarize-v1.md." in output
    assert "--- summarize-v1.md ---" in output
    assert "--- schemas/item_summary.json ---" in output
    assert f"--- raw: {raw_item.name} ---" in output
    assert "PQAI roadmap" in output or "quantum-resistant" in output
    assert '"relevance_score"' in output
