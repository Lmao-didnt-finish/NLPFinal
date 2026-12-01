---
name: nltk-freqdist
description: "Use when counting words with nltk.FreqDist: N, B, hapaxes, most_common, top-word lists."
---

# nltk-freqdist

**Primary:** nltk-expert  |  **Supporting:** test-engineer

- `fd = nltk.FreqDist(tokens)`; `fd.N()` = total tokens, `fd.B()` = distinct types (same as `len(fd)`), `fd.hapaxes()` = words occurring once, `fd.freq(w)` = count/N.
- `fd.most_common(n)` comes from `collections.Counter` (FreqDist subclasses it). Sort ties deterministically: `sorted(fd.items(), key=lambda kv: (-kv[1], kv[0]))`.
- Top words for the UI: lowercase alphabetic tokens minus stopwords, top 25, emitted as `[{"w":..., "n":...}]`.

**Read first:** `knowledge/nltk-expert/freqdist.md` (the sourced note behind this skill; check its `Verification:` line).
