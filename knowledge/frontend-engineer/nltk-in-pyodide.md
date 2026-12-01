# Running NLTK inside Pyodide (project notes)

**Sources**
- https://pyodide.org/en/314.0.8/usage/packages-in-pyodide.html
- https://www.nltk.org/data.html
- docs/04-netlify-capabilities.md

## Key facts
- `nltk` is a built-in Pyodide package (3.9.4 in 314.0.8); data packages are not bundled.
- NLTK data must be self-hosted and mounted into the virtual FS; `nltk.download()` should not be used in the browser.
- `nltk_part.py` is written NLTK-only so the same file runs in the build and in the worker.
- Unverified: first-load download size and time; this project measures and reports them.

## How we use it in this project
- Parity rule: pin build NLTK to the Pyodide version.

**Verification:** Mixed: package presence verified earlier from the Pyodide package list; load size and data layout are unverified until measured in a real browser.
