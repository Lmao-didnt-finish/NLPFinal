---
name: reverify-fast-changing-facts
description: "Use when facts may have changed: Netlify limits, spaCy releases and yanks, Pyodide package list and CDN version."
---

# reverify-fast-changing-facts

**Primary:** meta-agent  |  **Supporting:** netlify-engineer, pipeline-engineer, pyodide-engineer

- Re-check before freezing: PyPI release status for spaCy, the Pyodide package list for NLTK's version, Netlify build-image and function limits.
- Update the relevant knowledge note's `Verification:` line with the date.

**Read first:** `knowledge/meta-agent/claude-code-agents-and-skills.md` (the sourced note behind this skill; check its `Verification:` line).
