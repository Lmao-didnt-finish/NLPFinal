---
name: spacy-noun-chunks-lemmas
description: "Use when extracting noun phrases and lemma-based counts with spaCy (noun_chunks, lemma_, POS filtering)."
---

# spacy-noun-chunks-lemmas

**Primary:** spacy-expert  |  **Supporting:** test-engineer

- `doc.noun_chunks` yields base noun phrases headed by a noun; it needs the parser (`doc.has_annotation('DEP')`).
- Rank chunks by frequency of the lowercased lemma form; drop chunks whose root is a pronoun (`chunk.root.pos_ != 'PRON'`) and one-character chunks.
- Lemmas: `token.lemma_`. In spaCy 3 the lemmatizer is its own component; `en_core_web_sm` ships with one, but confirm via `nlp.pipe_names`.
- Filter by `token.pos_` (NOUN, PROPN, VERB, ADJ) for clean content-word lists.

**Read first:** `knowledge/spacy-expert/noun-chunks-deps-lemmas.md` (the sourced note behind this skill; check its `Verification:` line).
