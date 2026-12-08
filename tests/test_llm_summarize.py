from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def test_llm_summarize_stub_exits_nonzero(repo_root: Path) -> None:
    result = subprocess.run(
        [
            sys.executable,
            str(repo_root / "scripts" / "llm_summarize.py"),
            "example.txt",
        ],
        cwd=repo_root,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 2
    assert "stub" in result.stderr.lower()
