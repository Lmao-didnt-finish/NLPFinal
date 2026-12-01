---
name: pytest-nlp-tests
description: "Use when writing pytest tests for NLP code: metric correctness, schema validity, determinism, tiny-fixture tests."
---

# pytest-nlp-tests

**Primary:** test-engineer  |  **Supporting:** nltk-expert, spacy-expert, pipeline-engineer

- Test metrics on tiny hand-countable texts (e.g. 'a a b' -> TTR 2/3, hapax 1).
- Mark tests that need NLTK/spaCy data with `pytest.importorskip` so the suite explains what is missing instead of crashing.
- Validate every emitted JSON against `schema/text.schema.json`.
- Run the build twice and assert identical output.

**Read first:** `knowledge/test-engineer/testing.md` (the sourced note behind this skill; check its `Verification:` line).
