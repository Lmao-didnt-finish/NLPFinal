# spaCy named entities

**Sources**
- https://spacy.io/usage/linguistic-features#named-entities
- https://spacy.io/api/span

## Key facts
- `doc.ents` yields `Span` objects; label via `ent.label_` (string) or `ent.label` (hash).
- Token-level: `token.ent_iob_` (B/I/O) and `token.ent_type_`.
- You cannot assign `token.ent_iob` / `ent_type` directly; use `doc.set_ents` with `Span` objects (token indices) or `doc.char_span` for character offsets.
- Background: English labels include PERSON, NORP, FAC, ORG, GPE, LOC, DATE; models are trained on modern web/news text.

## How we use it in this project
- PERSON -> people; GPE/LOC/FAC -> places; ORG -> orgs; NORP kept separate.
- Normalise and blocklist for archaic text.

**Verification:** Mixed. Fetched on 30 Nov 2026: doc.ents, labels, set_ents. Background (unverified): label inventory and training-data remark.
