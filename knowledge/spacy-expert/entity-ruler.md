# spaCy EntityRuler

**Sources**
- https://spacy.io/api/entityruler
- https://spacy.io/usage/rule-based-matching

## Key facts
- Component string name: `entity_ruler`. Settings via `config` in `nlp.add_pipe` or `config.cfg`.
- Config: `phrase_matcher_attr` (e.g. `LOWER`), `validate` (default False), `overwrite_ents` (replace model entities on overlap, default False), `ent_id_sep` (default '||'), `matcher_fuzzy_compare` (v3.5).
- Patterns are dicts with `label` and `pattern`; a phrase pattern is a string, a token pattern is a list of token dicts.
- Methods: `add_patterns(list)`, `remove(id)` (v3.2.1; ValueError if missing), `to_disk(path)` (a `.jsonl` path saves patterns only; a directory saves `patterns.jsonl` + `cfg`), `from_disk(path)`.
- Background (not on the page): `nlp.add_pipe('entity_ruler', before='ner')` makes the statistical NER respect the ruler's matches.

## How we use it in this project
- Store project patterns in `data/entity_patterns.jsonl`; add the ruler before `ner`.

**Verification:** Mixed. Fetched on 30 Nov 2026: config options, pattern format, methods. Background (unverified): `before='ner'` placement.
