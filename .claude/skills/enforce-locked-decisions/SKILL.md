---
name: enforce-locked-decisions
description: "Use when checking work against the locked decisions: everything on Netlify, build-time NLTK+spaCy, live NLTK via Pyodide, JSON contract."
---

# enforce-locked-decisions

**Primary:** orchestrator  |  **Supporting:** meta-agent, pipeline-engineer

- Locked: no outside servers; NLTK and spaCy at build time -> static JSON; NLTK also live via Pyodide; no Functions/database roles.
- Reject scope that violates these and say which decision it breaks.
- Only the project lead can unlock a decision.

**Read first:** `docs/expert-roster.md` (the sourced note behind this skill; check its `Verification:` line).
