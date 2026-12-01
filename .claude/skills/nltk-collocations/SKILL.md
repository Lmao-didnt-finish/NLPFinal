---
name: nltk-collocations
description: "Use when finding word pairs with NLTK BigramCollocationFinder and PMI or likelihood-ratio scoring."
---

# nltk-collocations

**Primary:** nltk-expert  |  **Supporting:** test-engineer

- `finder = BigramCollocationFinder.from_words(tokens)`; scoring via `BigramAssocMeasures` (`pmi`, `likelihood_ratio`, `chi_sq`, `student_t`, `raw_freq`).
- Always filter: `finder.apply_freq_filter(2)` and `finder.apply_word_filter(lambda w: w in STOP or len(w) < 3)`; otherwise PMI returns one-off noise.
- Prefer `likelihood_ratio` for short texts (PMI over-rewards rare pairs). Emit `pair`, `score`, `count`.
- Sort ties deterministically. Document the measure used in the UI tooltip.

**Read first:** `knowledge/nltk-expert/collocations.md` (the sourced note behind this skill; check its `Verification:` line).
