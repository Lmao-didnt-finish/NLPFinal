---
name: pyodide-nltk-data-mounting
description: "Use when making NLTK data available inside Pyodide's virtual file system."
---

# pyodide-nltk-data-mounting

**Primary:** pyodide-engineer  |  **Supporting:** nltk-expert

- Fetch the static files (`/nltk_data/...`) and write them with `pyodide.FS.mkdirTree(dir)` and `pyodide.FS.writeFile(path, bytes)`; MEMFS is lost on reload.
- Then in Python: `nltk.data.path.insert(0, '/nltk_data')`.
- Layout must match NLTK: `tokenizers/punkt_tab/english/...`, `corpora/stopwords/english`, `sentiment/vader_lexicon/vader_lexicon.txt` (unzipped; verify against the installed NLTK's expected paths).
- Cache downloads with the HTTP cache; do not store in IndexedDB unless needed.

**Read first:** `knowledge/pyodide-engineer/file-system.md` (the sourced note behind this skill; check its `Verification:` line).
