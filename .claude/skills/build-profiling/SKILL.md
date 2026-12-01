---
name: build-profiling
description: "Use when measuring build time and memory of the Python step against Netlify limits."
---

# build-profiling

**Primary:** pipeline-engineer  |  **Supporting:** netlify-engineer, spacy-expert

- Time each stage (download, NLTK, spaCy, write) with `time.perf_counter()` and print a summary table in the build log.
- Load the spaCy model once; use `nlp.pipe`.
- If the build is too slow, commit generated JSON as a fallback (see netlify-build-limits-fallback).

**Read first:** `knowledge/netlify-engineer/build-and-python.md` (the sourced note behind this skill; check its `Verification:` line).
