---
name: netlify-headers-caching
description: "Use when setting HTTP headers and caching for .wasm, .json, .py and NLTK data assets on Netlify."
---

# netlify-headers-caching

**Primary:** netlify-engineer  |  **Supporting:** pyodide-engineer, frontend-engineer

- `[[headers]] for = "/data/*"` with `[headers.values] Cache-Control = "public, max-age=0, must-revalidate"` for JSON; long-lived immutable caching for versioned/hashed assets.
- Headers in netlify.toml are global across deploy contexts.
- Netlify serves `.wasm` with the right MIME type by default; verify in the browser network tab.

**Read first:** `knowledge/netlify-engineer/netlify-toml.md` (the sourced note behind this skill; check its `Verification:` line).
