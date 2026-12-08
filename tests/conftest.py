from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"

if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))


@pytest.fixture
def repo_root() -> Path:
    return ROOT


@pytest.fixture
def valid_processed_item(repo_root: Path) -> Path:
    return (
        repo_root
        / "data"
        / "processed"
        / "2026-12-7-eth-community-foundation-dates.json"
    )


@pytest.fixture
def raw_item(repo_root: Path) -> Path:
    return (
        repo_root / "data" / "raw" / "2026-12-7-eth-community-foundation-dates.txt"
    )
