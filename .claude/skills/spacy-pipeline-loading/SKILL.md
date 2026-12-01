---
name: spacy-pipeline-loading
description: "Use when loading or configuring a spaCy pipeline: model choice (sm vs md), nlp.pipe_names, disabling components, max_length."
---

# spacy-pipeline-loading

**Primary:** spacy-expert  |  **Supporting:** pipeline-engineer, netlify-engineer

- `nlp = spacy.load('en_core_web_sm')`. Default model: `en_core_web_sm`; `_md` is an optional accuracy bump; avoid `_trf` (PyTorch, too heavy for the build).
- Check `nlp.pipe_names` at start-up and assert tagger/parser/ner/lemmatizer are present; fail the build with a clear message otherwise.
- Do not disable the parser: `doc.noun_chunks` and dependency work need it. Do not disable NER.
- Speeches are far below `nlp.max_length` (default 1,000,000 chars); use `nlp.pipe` for many texts.
- Model details page could not be fetched; verify component list from the installed model's `meta.json` at build time.

**Read first:** `knowledge/spacy-expert/pipelines-and-model.md` (the sourced note behind this skill; check its `Verification:` line).
