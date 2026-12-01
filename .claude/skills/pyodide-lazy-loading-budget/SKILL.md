---
name: pyodide-lazy-loading-budget
description: "Use when keeping first-load cost low: lazy load Pyodide only after a button click, show progress, budget bytes."
---

# pyodide-lazy-loading-budget

**Primary:** pyodide-engineer  |  **Supporting:** frontend-engineer, netlify-engineer

- Do not load Pyodide on page load; load on first use of the live tab.
- Show stage messages: runtime, nltk, data files, ready.
- Measure transferred bytes in the network tab and record them in the README (unverified until measured).

**Read first:** `knowledge/pyodide-engineer/loading-packages.md` (the sourced note behind this skill; check its `Verification:` line).
