# PQAI Research Monitoring & Synthesis Pipeline

Professional agent-driven pipeline for tracking Ethereum PQAI progress.

## Architecture
- sources.yaml: configuration of what we watch
- data/raw/: ingested items (actual content collected)
- prompts/: versioned prompts
- schemas/: structured output definitions
- data/processed/: agent outputs
- digests/: human-reviewed final syntheses
- evals/: quality examples and notes
- scripts/: orchestration code

## Why this structure
Separates configuration from data, prompts from code, and raw outputs from reviewed artifacts. Makes the system evaluable, improvable, and explainable.

## Status
Initial setup. Sources and first schema/prompt not yet finalized.
