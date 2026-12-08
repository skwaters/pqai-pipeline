"""Shared repo paths for pipeline scripts."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "sources.yaml"
RAW_DIR = ROOT / "data" / "raw"
PROCESSED_DIR = ROOT / "data" / "processed"
DIGESTS_DIR = ROOT / "digests"
PROMPTS_DIR = ROOT / "prompts"
SCHEMAS_DIR = ROOT / "schemas"
ITEM_SUMMARY_SCHEMA = SCHEMAS_DIR / "item_summary.json"
SUMMARIZE_PROMPT = PROMPTS_DIR / "summarize-v1.md"
