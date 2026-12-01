# spaCy pipelines and en_core_web_sm

**Sources**
- https://spacy.io/usage/spacy-101
- https://spacy.io/usage/processing-pipelines
- https://spacy.io/models/en
- https://spacy.io/usage/models

## Key facts
- Load with `spacy.load('en_core_web_sm')`; inspect `nlp.pipe_names`.
- The English models page could NOT load model details ('Unable to load model details from GitHub'). Component list and size were not obtained from it; it describes the model as small, web-written text, no vectors.
- From the linguistic-features page: pipelines do not produce lemmas by default; a `Lemmatizer` component must be present (modes `lookup` and `rule`; rule mode needs `Token.pos`).
- Background: `en_core_web_sm` pipeline is tok2vec, tagger, parser, attribute_ruler, lemmatizer, ner. spaCy 3.8.x requires Python >=3.10,<3.16 (PyPI).
- Background: spaCy 3.8.20 (21 Nov 2026) was marked yanked on PyPI; pin another 3.8.x.

## How we use it in this project
- Assert components at start-up; do not disable parser or ner.
- Install the model as a wheel requirement.

**Verification:** Mixed. Fetched on 30 Nov 2026: lemmatizer behaviour; model page failed to load. Background (unverified): component list, Python range, yank status (from earlier PyPI research).
