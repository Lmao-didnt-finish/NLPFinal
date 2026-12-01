---
name: netlify-runtime-boundaries
description: "Use before proposing any server-side Python or backend: what Netlify can and cannot run."
---

# netlify-runtime-boundaries

**Primary:** netlify-engineer  |  **Supporting:** orchestrator, meta-agent, pyodide-engineer, pipeline-engineer, technical-writer

- Build step: real Python (Ubuntu 24.04 build image). Functions: JavaScript, TypeScript, Go only. Edge Functions: Deno. Netlify Server (early access): Node.js.
- Pyodide in the browser can run NLTK (built-in package) but not spaCy.
- Therefore: NLTK + spaCy at build time -> static JSON; NLTK live in the browser via Pyodide.
- Reject proposals for hidden Python-in-Functions tricks or external API hosts unless the project lead explicitly approves a fallback.

**Read first:** `knowledge/netlify-engineer/functions-and-limits.md` (the sourced note behind this skill; check its `Verification:` line).
