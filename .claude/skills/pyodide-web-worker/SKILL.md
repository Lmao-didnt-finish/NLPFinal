---
name: pyodide-web-worker
description: "Use when running Pyodide in a Web Worker so the UI never freezes."
---

# pyodide-web-worker

**Primary:** pyodide-engineer  |  **Supporting:** frontend-engineer

- Pyodide needs a module worker: `new Worker('./worker.mjs', {type: 'module'})`; classic `importScripts` is not supported.
- Pattern: request id -> `postMessage({id, ...})` -> worker replies `{id, result|error}`; wrap in a promise.
- Worker cannot touch the DOM; return plain JSON-serialisable data (`result.toJs()` / `JSON.stringify` in Python).

**Read first:** `knowledge/pyodide-engineer/webworker.md` (the sourced note behind this skill; check its `Verification:` line).
