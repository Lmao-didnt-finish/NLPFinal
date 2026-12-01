# Pinning dependencies and installing the spaCy model

**Sources**
- https://pypi.org/project/spacy
- https://spacy.io/usage/models
- https://pyodide.org/en/314.0.8/usage/packages-in-pyodide.html

## Key facts
- spaCy 3.8.x supports Python >=3.10,<3.16 (PyPI metadata, earlier research).
- spaCy 3.8.20 (21 Nov 2026) was marked yanked on PyPI; pin another 3.8.x and re-check.
- Install `en_core_web_sm` through a pip requirement pointing to the release wheel (pattern in `spacy-model-wheel-install`).
- NLTK pinned to 3.9.4 to match Pyodide 314.0.8's built-in version.
- NLTK data: see data-downloads.md.

## How we use it in this project
- `requirements.txt`: nltk==3.9.4, spacy==3.8.x, model wheel, jsonschema, pytest.

**Verification:** Mixed. Fetched on 30 Nov 2026: Pyodide's NLTK version and earlier PyPI check. Background (unverified): wheel URL pattern; verify before committing.
