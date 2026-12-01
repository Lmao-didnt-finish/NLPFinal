---
name: netlify-toml-config
description: "Use when writing or changing netlify.toml: build command, PYTHON_VERSION, publish dir, env vars, contexts."
---

# netlify-toml-config

**Primary:** netlify-engineer  |  **Supporting:** pipeline-engineer

- `[build]` keys: `base`, `publish`, `command` (runs in Bash), `environment`. Context overrides with `[context.production]`, `[context.deploy-preview]`, `[context.branch-deploy]`.
- `[[headers]]` and `[[redirects]]` are global (NOT context-aware). netlify.toml wins over the Netlify UI.
- Python: set `PYTHON_VERSION` in `[build.environment]` (or `runtime.txt` / `Pipfile`). Build image is Ubuntu 24.04.
- Command must install dependencies explicitly: `pip install -r requirements.txt && python scripts/analyze.py`.

**Read first:** `knowledge/netlify-engineer/netlify-toml.md` (the sourced note behind this skill; check its `Verification:` line).
