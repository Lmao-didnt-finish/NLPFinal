---
name: python-dependency-pinning
description: "Use when writing requirements.txt: pin NLTK to match Pyodide, pin a non-yanked spaCy 3.8.x, check release status."
---

# python-dependency-pinning

**Primary:** pipeline-engineer  |  **Supporting:** netlify-engineer, spacy-expert, nltk-expert

- Pin NLTK to the version Pyodide ships (3.9.4 in Pyodide 314.0.8) so build and browser behave alike; re-check the Pyodide package list before freezing.
- Pin `spacy==3.8.x` with an exact patch release that is NOT yanked (3.8.20 was yanked on PyPI on 21 Nov 2026; verify at pin time).
- Python on Netlify: `PYTHON_VERSION = "3.12"` (inside spaCy's supported range).
- Add `jsonschema` and `pytest` for build-time validation and tests.

**Read first:** `knowledge/pipeline-engineer/requirements-and-models.md` (the sourced note behind this skill; check its `Verification:` line).
