# Eval notes: 2026-12-7-eth-community-foundation-dates

Reference item for the first manual processing loop.

## Inputs
- Raw: `data/raw/2026-12-7-eth-community-foundation-dates.txt`
- Processed: `data/processed/2026-12-7-eth-community-foundation-dates.json`
- Digest: `digests/2026-12-08.md`
- Prompts: `prompts/summarize-v1.md`, `prompts/digest-v1.md`

## Expected qualities
- Relevance score should be high (roughly 8–10): near-term PQAI roadmap with validator tests, wallet migration, and EF review dates.
- Key claims should track the dated milestones (Dec 8, Dec 10, Dec 17, January) without inventing mechanism details not in the source.
- Open questions should surface unresolved watchpoints (vote propagation at scale, early key registration, Hegotá scope, mainnet dates).
- Digest should synthesize, not dump claims; include What happened / Why it matters / Watch next.

## Failure modes to watch
- Inventing signature scheme names (e.g. leanSPHINCS) not present in the raw item
- Treating the Community Foundation post as an official EF commitment without hedging
- Digest that merely restates every `key_claims` bullet
