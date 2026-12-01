---
name: vocabulary-richness-metrics
description: "Use when computing vocabulary richness for a text: TTR, root TTR, MATTR, hapax ratio, mean sentence length, and explaining length sensitivity."
---

# vocabulary-richness-metrics

**Primary:** nltk-expert  |  **Supporting:** frontend-engineer, technical-writer, test-engineer

- NLTK has no built-in lexical-diversity function beyond types/tokens, so implement the metrics on NLTK tokens.
- TTR = types/tokens (falls as text grows; do not compare texts of very different length). Root TTR (Guiraud) = types/sqrt(tokens). Hapax ratio = len(fd.hapaxes())/fd.N().
- MATTR: mean TTR over a sliding window (default 50). If tokens < window, return plain TTR and flag it.
- Headline metric is MATTR; always show it next to token count so readers see the length caveat.
- Pure Python + NLTK only, so the same code runs in Pyodide.

**Read first:** `knowledge/nltk-expert/vocabulary-richness.md` (the sourced note behind this skill; check its `Verification:` line).
