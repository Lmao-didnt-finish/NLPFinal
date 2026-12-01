---
name: pyodide-loading
description: "Use when loading Pyodide and Python packages in the browser: loadPyodide, loadPackage, micropip."
---

# pyodide-loading

**Primary:** pyodide-engineer  |  **Supporting:** nltk-expert, netlify-engineer

- `loadPyodide()` from the pinned `pyodide.mjs`. `await pyodide.loadPackage('nltk')` loads a package from the official Pyodide repository with its dependencies.
- `micropip.install` is for pure-Python wheels; spaCy is compiled and not available.
- `pyodide.loadPackagesFromImports(code)` loads only Pyodide-distribution packages.

**Read first:** `knowledge/pyodide-engineer/loading-packages.md` (the sourced note behind this skill; check its `Verification:` line).
