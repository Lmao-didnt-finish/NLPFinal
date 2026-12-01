# Testing notes (pytest, schema, parity, browser)

**Sources**
- https://docs.pytest.org/
- https://python-jsonschema.readthedocs.io/
- https://playwright.dev/python/

## Key facts
- `pytest.importorskip('nltk')` skips tests cleanly when a dependency is missing.
- `jsonschema.validate(instance, schema)` raises `ValidationError` on mismatch.
- Playwright (Python) can drive Chromium for browser checks.

## How we use it in this project
- Unit tests on tiny texts; schema validation of every JSON; determinism by building twice; parity of build vs Pyodide numbers.

**Verification:** Background knowledge, NOT fetched this session. Re-check against the official page before relying on it.
