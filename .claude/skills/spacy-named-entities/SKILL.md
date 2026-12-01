---
name: spacy-named-entities
description: "Use when extracting people, places and organisations with spaCy doc.ents and mapping labels to the JSON contract."
---

# spacy-named-entities

**Primary:** spacy-expert  |  **Supporting:** test-engineer, technical-writer

- `doc.ents` yields `Span`s; label via `ent.label_`.
- Map: PERSON -> people; GPE, LOC, FAC -> places; ORG -> orgs; NORP -> groups (kept separate, never mixed into places).
- Count by normalised text (see spacy-entity-normalisation) and emit `{text, n}` sorted by count desc then text.
- Expect mistakes on 18th/19th century speeches; keep a short log of known false positives for the report.

**Read first:** `knowledge/spacy-expert/entities.md` (the sourced note behind this skill; check its `Verification:` line).
