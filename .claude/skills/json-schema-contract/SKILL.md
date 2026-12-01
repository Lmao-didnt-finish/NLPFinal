---
name: json-schema-contract
description: "Use when designing, changing or validating the JSON files the build emits and the site reads."
---

# json-schema-contract

**Primary:** pipeline-engineer  |  **Supporting:** frontend-engineer, test-engineer, nltk-expert, spacy-expert, orchestrator

- Contract lives in `docs/05-architecture-recommendation.md` and `schema/text.schema.json`. Only the pipeline engineer edits the schema; the orchestrator approves changes.
- Every emitted file is validated with `jsonschema` before the build succeeds.
- Additive changes only without orchestrator sign-off; renames break the frontend and tests.
- Sort all lists deterministically and round floats to 4 decimals.

**Read first:** `docs/05-architecture-recommendation.md` (the sourced note behind this skill; check its `Verification:` line).
