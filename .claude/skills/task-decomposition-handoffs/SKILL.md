---
name: task-decomposition-handoffs
description: "Use when breaking work into tasks, ordering dependencies and defining handoffs between agents."
---

# task-decomposition-handoffs

**Primary:** orchestrator  |  **Supporting:** nltk-expert, spacy-expert, corpus-curator, pipeline-engineer, pyodide-engineer, frontend-engineer, netlify-engineer, test-engineer, technical-writer, meta-agent

- Follow work packages A-H in `docs/05-architecture-recommendation.md` and the activation order in `docs/expert-roster.md`.
- Launch every expert whose inputs are ready in parallel; wait only on real dependencies.
- A handoff names: inputs (files), outputs (files), done-when check, and the reviewer.
- Every expert reads its knowledge folder first; tell it so in the brief.

**Read first:** `docs/05-architecture-recommendation.md` (the sourced note behind this skill; check its `Verification:` line).
