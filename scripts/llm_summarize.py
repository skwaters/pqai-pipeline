#!/usr/bin/env python3
"""Stub for future live LLM summarization.

Next seam for automation:
  1. Read a raw item and build the same package as prepare_summary.py
  2. Call an LLM API with prompts/summarize-v1.md
  3. Validate the response against schemas/item_summary.json
  4. Write data/processed/<stem>.json

Required later (not implemented yet):
  - OPENAI_API_KEY or another provider credential in the environment
  - Provider SDK / HTTP client dependency
"""

from __future__ import annotations

import argparse
import os
import sys


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Summarize a raw item via LLM (not implemented yet)."
    )
    parser.add_argument("raw", help="Raw filename or path")
    parser.add_argument(
        "--provider",
        default="openai",
        help="LLM provider stub label (default: openai)",
    )
    args = parser.parse_args()

    has_key = bool(os.getenv("OPENAI_API_KEY") or os.getenv("ANTHROPIC_API_KEY"))
    key_note = "API key env var detected" if has_key else "no API key env var detected"

    raise NotImplementedError(
        "llm_summarize.py is a stub. Use `make prepare RAW=...` for the manual loop "
        f"until live provider calls are wired ({args.provider}; {key_note}). "
        f"Requested raw item: {args.raw}"
    )


if __name__ == "__main__":
    try:
        sys.exit(main())
    except NotImplementedError as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(2)
