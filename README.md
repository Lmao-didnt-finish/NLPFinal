# Speech & Lyrics Analyzer (NLTK + spaCy on Netlify)

NLP final project. A static site that analyzes public-domain speeches with **both** libraries, built by a team of Claude Code subagents (see `CLAUDE.md`).

| NLTK | spaCy |
|---|---|
| vocabulary richness (TTR, root TTR, MATTR, hapax ratio) | people, places, organisations, groups (entities + EntityRuler) |
| sentiment by section (VADER) | noun phrases (lemma-based) |
| top words (FreqDist, stopwords) and collocations | "we + verb" dependency insights |

## Architecture (everything on Netlify, no outside servers)
```
Netlify build (Python 3.12)
  scripts/fetch_corpus.py -> NLTK data + inaugural corpus
  scripts/analyze.py      -> NLTK + spaCy -> site/data/*.json (validated against schema/text.schema.json)
                          -> site/py/nltk_part.py + site/nltk_data/ (same NLTK code for the browser)
site/ (static, Netlify CDN)
  Explore tab: reads the JSON
  Live tab:    Pyodide in a module Web Worker runs nltk_part.py on the visitor's text (NLTK only)
```
Why: Netlify Functions run JavaScript/TypeScript/Go only; Python runs only at build time; Pyodide has NLTK but not spaCy. Details in `docs/04-netlify-capabilities.md` and `docs/05-architecture-recommendation.md`.

## Deploy on Netlify
1. app.netlify.com -> **Add new project** -> **Import an existing project** -> **GitHub** -> pick this repository.
2. Do not change build settings: `netlify.toml` sets the command (`pip install -r requirements.txt && python scripts/analyze.py`), publish folder `site`, and `PYTHON_VERSION = 3.12`.
3. Click **Deploy**. Every push to `main` redeploys.
4. If the build fails, open the deploy log, copy the first error, and give it to the orchestrator: "@agent-orchestrator The Netlify build failed with this error: ... Have the Netlify engineer fix it."

## Run locally
```
pip install -r requirements-dev.txt
python scripts/analyze.py          # needs network for NLTK data
python -m pytest                   # tests skip themselves if NLTK/spaCy data are missing
python -m http.server -d site      # open http://localhost:8000
```

## What has and has not been verified (honest status)
Authored in a sandbox **without network access, so NLTK and spaCy could not be installed there**. Therefore:
- **Verified:** the pure-Python logic (MATTR, sectioning, entity normalisation, schema validation; `pytest` passes) and the frontend in a real browser (Chromium via Playwright, desktop and phone width, no console errors) against **test fixture data** (not committed).
- **Also exercised:** `nltk_part.py` against a minimal local stand-in for NLTK, only to check the code paths. Not a substitute for real NLTK.
- **NOT yet verified (first real check is the Netlify build):** real NLTK and spaCy runs, the pinned `en_core_web_sm` wheel URL, NLTK data paths in `export_browser_assets`, VADER lexicon loading in Pyodide, the Pyodide CDN version/URL (`v314.0.8`, taken from the Pyodide docs), and first-load size of the live tab.
- `scripts/analyze.py` fails loudly with a clear message if a download or component is missing.
- Build-vs-browser parity (same text, same NLTK numbers) is designed for (one shared file, pinned NLTK 3.9.4) but **not yet tested**.

## Known limitations
- VADER is built for modern social-media text; oratory scores near neutral.
- spaCy models are trained on modern text; expect entity mistakes on historical speeches (e.g. titles of address, deity references). A blocklist and a small EntityRuler pattern file handle the known cases.
- spaCy results exist only for the curated speeches (build time). The live tab is NLTK-only.
- JSON field `collocations[].score` is the likelihood ratio (the early architecture doc listed `pmi`; the schema in `schema/` is authoritative).

## Layout
`docs/` research + roster + agent brains · `knowledge/` per-agent sourced notes · `.claude/` agents and skills · `scripts/` build · `schema/` · `tests/` · `site/` · `data/entity_patterns.jsonl`
