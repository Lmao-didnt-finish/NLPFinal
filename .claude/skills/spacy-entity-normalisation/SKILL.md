---
name: spacy-entity-normalisation
description: "Use when cleaning spaCy entity output for historical text: strip 'the' and possessives, add EntityRuler rules or a blocklist."
---

# spacy-entity-normalisation

**Primary:** spacy-expert  |  **Supporting:** corpus-curator, test-engineer

- Normalise before counting: strip leading 'the', trailing possessive `'s`, surrounding punctuation; title-case consistently.
- EntityRuler: `ruler = nlp.add_pipe('entity_ruler', before='ner')` so the statistical NER respects your patterns; set `overwrite_ents=True` only when you deliberately override model output.
- Pattern format: `{'label': 'PERSON', 'pattern': 'Fellow-Citizens'}` is NOT a person: use a blocklist for false positives, ruler patterns for known true entities (e.g. Founders, rivers, States).
- Store patterns in `data/entity_patterns.jsonl` (ruler `to_disk` JSONL format) so they are reviewable and versioned.

**Read first:** `knowledge/spacy-expert/entity-ruler.md` (the sourced note behind this skill; check its `Verification:` line).
