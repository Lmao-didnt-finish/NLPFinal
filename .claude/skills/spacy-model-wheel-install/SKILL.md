---
name: spacy-model-wheel-install
description: "Use when pinning and installing a spaCy model as a pip dependency for Netlify builds."
---

# spacy-model-wheel-install

**Primary:** pipeline-engineer  |  **Supporting:** spacy-expert, netlify-engineer

- Install the model as a requirement (wheel URL from the explosion/spacy-models GitHub releases) rather than `spacy download` at build time.
- Pattern (verify the URL resolves before committing): `en_core_web_sm @ https://github.com/explosion/spacy-models/releases/download/en_core_web_sm-3.8.0/en_core_web_sm-3.8.0-py3-none-any.whl`.
- Model minor version must match the spaCy minor version (3.8.x with 3.8.0 model).
- Test locally or in a deploy preview before relying on it.

**Read first:** `knowledge/pipeline-engineer/requirements-and-models.md` (the sourced note behind this skill; check its `Verification:` line).
