---
name: spacy-dependency-patterns
description: "Use when mining rhetoric with spaCy dependency parses, e.g. verbs whose subject is 'we' or 'I'."
---

# spacy-dependency-patterns

**Primary:** spacy-expert  |  **Supporting:** technical-writer

- Navigate with `token.dep_`, `token.head`, `token.children`, `token.subtree`.
- 'We + verb' insight: tokens with `dep_ == 'nsubj'` and `lower_ == 'we'`; take `token.head.lemma_` when `head.pos_ in {'VERB','AUX'}`.
- Skip auxiliaries when a main verb exists (e.g. 'we shall resolve' -> resolve).
- Emit `we_verbs: [{lemma, n}]`. Parses of long periodic sentences are noisy; say so in the limitations.

**Read first:** `knowledge/spacy-expert/noun-chunks-deps-lemmas.md` (the sourced note behind this skill; check its `Verification:` line).
