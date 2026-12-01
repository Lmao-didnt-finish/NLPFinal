---
name: netlify-build-limits-fallback
description: "Use when the Netlify build is slow, fails, or hits limits: measure, then fall back to committed JSON."
---

# netlify-build-limits-fallback

**Primary:** netlify-engineer  |  **Supporting:** pipeline-engineer, orchestrator

- Measure build duration from the deploy log first.
- Fallback: commit generated `site/data/*.json` and make `analyze.py` skippable via env var `SKIP_ANALYSIS=1`.
- Confirm current limits for the team's plan in the Netlify dashboard; do not quote limits from memory.

**Read first:** `knowledge/netlify-engineer/functions-and-limits.md` (the sourced note behind this skill; check its `Verification:` line).
