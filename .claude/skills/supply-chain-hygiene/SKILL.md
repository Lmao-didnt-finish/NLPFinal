---
name: supply-chain-hygiene
description: "Use when loading third-party scripts or runtimes: pin exact versions, prefer self-hosting, no secrets."
---

# supply-chain-hygiene

**Primary:** netlify-engineer  |  **Supporting:** pyodide-engineer, frontend-engineer

- Pin the Pyodide CDN URL to an exact version (e.g. `https://cdn.jsdelivr.net/pyodide/v314.0.8/full/`); never use `latest`.
- Prefer self-hosting small assets. Chart library pinned to an exact version, or hand-drawn SVG (no dependency).
- No API keys exist in this project; keep it that way.

**Read first:** `knowledge/pyodide-engineer/loading-packages.md` (the sourced note behind this skill; check its `Verification:` line).
