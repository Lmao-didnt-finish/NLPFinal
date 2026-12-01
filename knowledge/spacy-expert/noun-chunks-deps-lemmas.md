# spaCy noun chunks, dependencies and lemmas

**Sources**
- https://spacy.io/usage/linguistic-features

## Key facts
- `doc.noun_chunks` yields base noun phrases headed by a noun and requires a parse; each chunk has `root.text`, `root.dep_`, `root.head.text`.
- Navigation: `token.dep_`, `token.head`, `token.children`, `token.lefts`, `token.rights`, `token.subtree`, `token.ancestors`; `left_edge` / `right_edge` (add +1 to `right_edge.i` for slicing). Check parse with `doc.has_annotation('DEP')`.
- Lemmas come from a `Lemmatizer` component (spaCy v3).

## How we use it in this project
- 'we + verb' = tokens with `dep_ == 'nsubj'` and `lower_ == 'we'`, take `head.lemma_`.
- Rank chunks by lowercased lemma form; drop pronoun-rooted chunks.

**Verification:** Fetched from the official page(s) on 30 Nov 2026.
