---
name: build-browser-parity-testing
description: "Use when proving the Pyodide NLTK output equals the build-time NLTK output for the same text."
---

# build-browser-parity-testing

**Primary:** test-engineer  |  **Supporting:** pyodide-engineer, nltk-expert

- Pick 3 fixed texts; run `nltk_part.analyze_text` in the build and in the browser worker; compare numbers within 1e-6.
- Differences usually come from different NLTK versions or data packages: check versions first.
- Record the result in `reports/parity.md`.

**Read first:** `knowledge/test-engineer/testing.md` (the sourced note behind this skill; check its `Verification:` line).
