# 04 · What Netlify can and cannot run (checked Nov 30, 2026)

## TL;DR

| Capability | Python? | Verdict for this project |
|---|---|---|
| **Build step** (Ubuntu 24.04 build image) | **Yes**: any official Python via `PYTHON_VERSION`, `runtime.txt`, or `Pipfile`; pip and Pipenv included | ✅ Run NLTK + spaCy here |
| **Serverless Functions** | **No**: JavaScript, TypeScript, or Go only | ❌ Cannot host NLTK/spaCy |
| **Background / Scheduled Functions** | No (same runtimes) | ❌ |
| **Edge Functions** | No: Deno (JS/TS) | ❌ |
| **Netlify Server** (Early Access) | No: Node.js only | ❌ |
| **Pyodide in the browser** | Yes, with limits | ⚠️ NLTK yes, **spaCy no** (not in the package index) |

## 1. Build time: the one place real Python runs

- The build image is **Ubuntu 24.04**. Python default is "3.x"; any official version can be set with the `PYTHON_VERSION` build environment variable, a `Pipfile`, or a `runtime.txt`.
- `pip` and `Pipenv` are available at build time.
- Netlify's own example sets it in `netlify.toml`:
  ```toml
  [build]
    command = "mkdocs build"
    publish = "site/"
    environment = { PYTHON_VERSION = "3.13" }
  ```
- Netlify's functions marketing page lists **build-time compute: 15-minute limit, "almost any language"**, with 6 to 36 GB memory depending on plan. That page is a marketing summary, so confirm current limits for your plan in the dashboard.
- **Recommendation:** pin `PYTHON_VERSION = "3.12"`. It is comfortably inside spaCy's supported range (`>=3.10,<3.16`), and 3.12 wheels are widely available.
- Don't rely on implicit dependency installation. Install explicitly in the build command: `pip install -r requirements.txt && python scripts/analyze.py && <frontend build>`.
- Build-time Python can write files into the published directory. That is the architecture's core trick (see `05-architecture-recommendation.md`).

## 2. Netlify Functions: no Python

- Docs: "Currently, you can deploy functions built with TypeScript, JavaScript, and Go."
- Limits (functions configuration docs):

| Limit | Value |
|---|---|
| Synchronous execution | 60 s (not configurable) |
| Scheduled execution | 30 s |
| Background execution | 15 min |
| Memory | 1024 MB default, configurable to 4096 MB (credit-based plans) |
| Buffered request/response | 6 MB (≈4.5 MB for base64 binary) |
| Streamed response | 20 MB |
| Background payload | 256 KB |

- An older Netlify marketing page still says "10 seconds" for sync functions. The current docs say 60 s. Trust the docs and re-check at implementation time.
- **Do not** design around hidden Python tricks (bundling a Python binary into a JS function, etc.). They are unsupported and fragile. A Go or JS port of NLP would not be NLTK/spaCy and would not satisfy the assignment.
- A function *could* proxy to a Python API hosted elsewhere (Hugging Face Spaces, Render, etc.). That keeps the site on Netlify but moves the NLP off Netlify. Treat as a last-resort fallback and disclose it to the instructor.

## 3. Netlify Server (new, Early Access)

- Long-lived **Node.js** server (Express/Fastify/Hono/Koa). Available on credit-based plans only; limits apply (up to 3 instances, scales to zero). **No Python.**
- Not an option for this app.

## 4. Pyodide (Python in the browser via WebAssembly)

What Pyodide offers on a static Netlify site:
- Latest docs seen: **Pyodide 314.0.x**. Packages load with `pyodide.loadPackage()` or `micropip.install()`.
- **`nltk` 3.9.4 is in the built-in package list**, along with `numpy`, `regex`, `pandas`, `scikit-learn`, `networkx`.
- **spaCy is NOT in the built-in list**. `micropip` only handles pure-Python wheels or packages built for Pyodide. spaCy and its dependencies (thinc, cymem, preshed, murmurhash, srsly, blis) are compiled extensions. Only community experiments exist (e.g., `SyedAhkam/spacy-wasm`, a Rust-to-WASM port of spaCy's English pipeline). These are not production-grade, so **do not depend on them**.

Practical Pyodide constraints (from general knowledge; **a spike should confirm**):
- First load downloads the runtime plus packages: expect several MB to tens of MB and a few seconds on first visit. Use a Web Worker so the UI stays responsive, and show a loading state.
- NLTK data (`vader_lexicon`, `punkt_tab`, `stopwords`) is not bundled. Self-host the files as static assets, write them into Pyodide's virtual filesystem, and set `nltk.data.path`. Do not rely on `nltk.download()` in the browser.
- Self-host or pin the Pyodide CDN files (the pinned version may change; verify the current CDN path).
- Netlify serves the static files fine; no special config needed beyond sensible `Cache-Control` headers.

**Where Pyodide helps:** an optional "paste your own text" tab that runs **NLTK only** (richness + VADER) live in the browser. Entities/noun chunks for pasted text would be unavailable, so the UI must say so.

## 5. Other Netlify facts worth knowing
- Netlify Functions run on AWS Lambda, so env-var and payload limits follow Lambda conventions.
- Edge Functions: Deno runtime, 50 ms CPU limit per request. Irrelevant here.
- Netlify Blobs / Database exist but are unnecessary for a read-only precomputed dataset.

## Verification status
| Claim | Source | Confidence |
|---|---|---|
| Functions = TS/JS/Go | Netlify functions overview docs | High |
| Sync 60 s / 6 MB / 20 MB etc. | Netlify functions configuration docs | High |
| Python at build via `PYTHON_VERSION`, Ubuntu 24.04 | Netlify "available software at build time" docs | High |
| 15-min build-time compute | Netlify functions marketing page | Medium. Confirm for your plan. |
| Server is Node-only | Netlify Server docs | High |
| nltk in Pyodide, spaCy absent | Pyodide 314.0.8 package list | High |
| Pyodide load size and NLTK-data workflow | General knowledge | **Low. Needs a spike.** |

## Sources
- https://docs.netlify.com/build/functions/overview/
- https://docs.netlify.com/build/functions/configuration.md
- https://docs.netlify.com/build/configure-builds/available-software-at-build-time/
- https://www.netlify.com/blog/announcing-configurable-python-versions-in-netlify-builds/
- https://docs.netlify.com/build/server/
- https://pyodide.org/en/314.0.8/usage/packages-in-pyodide.html
- https://github.com/pyodide/pyodide/issues/731
