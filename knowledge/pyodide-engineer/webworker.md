# Pyodide in a Web Worker

**Sources**
- https://pyodide.org/en/stable/usage/webworker.html

## Key facts
- Pyodide requires a module-type worker because `pyodide.asm.mjs` is an ES module; classic workers using `importScripts()` are not supported.
- Workers run Python in a separate thread so long synchronous work does not block the UI; they have their own global context and cannot touch the DOM.
- Docs example loads `https://cdn.jsdelivr.net/pyodide/v314.0.8/full/pyodide.mjs`, calls `loadPyodide()` once and reuses the promise, on message loads `loadPackagesFromImports`, runs `runPythonAsync(python, {globals})` and posts `{result, id}` or `{error, id}`.
- Create the worker with `new Worker('./webworker.mjs', { type: 'module' })`; wrap `postMessage` in a promise keyed by a unique id.

## How we use it in this project
- `site/js/worker.mjs` follows this pattern; version pinned in one constant.

**Verification:** Fetched from the official page(s) on 30 Nov 2026.
