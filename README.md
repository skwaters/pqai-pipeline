# PQAI Research Monitoring & Synthesis Pipeline

Agent-assisted pipeline for tracking Ethereum post-quantum / PQAI progress: watch configured sources, capture raw items, summarize them into schema-validated JSON, then synthesize short human digests.

## Pipeline

```text
sources.yaml → data/raw/ → summarize prompt + schema → data/processed/ → digest prompt → digests/
```

| Path | Role |
| --- | --- |
| `sources.yaml` | What we watch (web, GitHub, X accounts) |
| `data/raw/` | Ingested source content |
| `prompts/` | Versioned prompts (`summarize-v1`, `digest-v1`) |
| `schemas/` | Structured output contracts |
| `data/processed/` | Schema-shaped agent summaries |
| `digests/` | Human-facing syntheses |
| `evals/` | Quality notes / expected behaviors |
| `scripts/` | Orchestration and validation CLI |

Configuration stays separate from data, prompts stay separate from code, and raw outputs stay separate from reviewed digests—so the system is evaluable and improvable.

## Quick start

```bash
make install
make status
make validate
make test
make pending
make prepare RAW=2026-12-7-eth-community-foundation-dates.txt
```

`make install` creates `.venv/` and installs dependencies there (required on modern macOS Python).

Unit tests cover schema validation, pending-item detection, prompt packaging, status helpers, and the LLM stub.

### Manual processing loop

1. Drop a raw item in `data/raw/`.
2. Run `make prepare RAW=<filename>` and paste the package into an AI chat.
3. Save the JSON response as `data/processed/<same-stem>.json`.
4. Run `make validate`.
5. Use `prompts/digest-v1.md` plus the processed JSON to write `digests/<date>.md`.

Live LLM API calls are deferred. `scripts/llm_summarize.py` is an explicit stub for that next seam.

## Status

- Sources configured (web + X accounts)
- First raw → processed → digest loop complete: see `digests/2026-12-08.md`
- Processed outputs validated via JSON Schema + `make validate`
- Unit tests via `make test`; CI runs validate + test on push/PR
- Live ingestion and provider-backed summarization not wired yet
