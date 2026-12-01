# Pyodide: loading packages

**Sources**
- https://pyodide.org/en/stable/usage/loading-packages.html
- https://pyodide.org/en/314.0.8/usage/packages-in-pyodide.html

## Key facts
- Only the standard library is available by default; load others with `micropip.install()` or `pyodide.loadPackage()`.
- `micropip.install` is async; installs pure-Python wheels from PyPI and Pyodide/Emscripten wheels from the jsDelivr CDN or custom URLs ending in `.whl`.
- `pyodide.loadPackage(name | [names])` loads from the official Pyodide repository with dependencies; custom URLs get no dependency resolution.
- `pyodide.loadPackagesFromImports(code)` downloads only packages in the Pyodide distribution, not PyPI.
- Pyodide itself is loaded from `https://cdn.jsdelivr.net/pyodide/v314.0.8/full/` in the docs.
- From earlier research of the 314.0.8 package list: `nltk` 3.9.4 is built in; spaCy is not (compiled dependencies thinc, cymem, preshed, murmurhash, srsly, blis).

## How we use it in this project
- `await pyodide.loadPackage('nltk')`; never plan for spaCy in the browser.
- Pin the CDN URL; lazy-load on first use.

**Verification:** Fetched from the official page(s) on 30 Nov 2026. The package-list statement comes from the earlier fetch of the 314.0.8 package page.
