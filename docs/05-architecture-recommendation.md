# 05 · Recommended architecture

## Decision

**Build-time Python pipeline + static frontend on Netlify, with an optional Pyodide (NLTK-only) live tab.**

```
 data/raw/*.txt  ──►  scripts/analyze.py  (runs on Netlify build, Python 3.12)
 (public domain)       ├─ NLTK: tokens, stopwords, FreqDist, collocations,
                       │        richness (MATTR/TTR/hapax), VADER per section
                       └─ spaCy: PERSON/GPE/LOC entities, noun chunks,
                                 lemmas, "we + verb" dependency insights
                              │
                              ▼
                  public/data/*.json  (one per text + index.json)
                              │
                              ▼
        static frontend (HTML/JS, charts)  ──►  Netlify CDN
                              │
        (optional) Pyodide worker: NLTK-only analysis of pasted text
```

### Why this wins
1. It is the **only** option where genuine NLTK **and** spaCy both run inside Netlify's platform. Functions have no Python, and spaCy is not available in Pyodide.
2. Both libraries run in **one app and one pipeline** (`analyze.py`), which satisfies the "BOTH in one app" requirement honestly.
3. Zero runtime cost, no cold starts, no timeouts; the deployed site is fast and static.
4. Deterministic and reproducible: same inputs give same JSON.

### Trade-offs to disclose in the report
- The deployed site analyses **a curated corpus**, not arbitrary text, for entities and noun chunks. NLP results are computed at build time.
- The optional live tab supports only the NLTK half.
- If the instructor insists on *runtime* spaCy, the only options are an external Python host called from a Netlify Function (leaves Netlify) or an experimental WASM build (risky). Not recommended.

## Repo layout

```
/
├─ netlify.toml
├─ requirements.txt
├─ data/
│  ├─ raw/                 # vendored .txt (public domain)
│  ├─ manifest.json        # id,title,speaker,year,source_url,license_note
│  └─ nltk_data/           # vendored vader_lexicon, punkt_tab, stopwords
├─ scripts/
│  ├─ analyze.py           # orchestrates both libs → JSON
│  ├─ nltk_part.py
│  └─ spacy_part.py
├─ site/                   # static frontend source (or Vite app)
│  └─ public/data/         # generated JSON lands here (gitignored or committed)
├─ docs/                   # this folder
└─ SOURCES.md
```

## `netlify.toml` (starting point, unverified)

```toml
[build]
  command = "pip install -r requirements.txt && python scripts/analyze.py && npm run build"
  publish = "dist"
  environment = { PYTHON_VERSION = "3.12", NLTK_DATA = "data/nltk_data" }
```
If the frontend is plain HTML with no Node step, drop `npm run build` and have `analyze.py` write straight into the publish directory.

`requirements.txt` should pin: `nltk`, a non-yanked `spacy==3.8.x`, and the `en_core_web_sm` wheel URL (see `02-spacy.md`).

## JSON contract (per text, `public/data/<id>.json`)

```json
{
  "id": "1865-lincoln",
  "meta": {"title": "...", "speaker": "...", "year": 1865, "source_url": "..."},
  "stats": {"tokens": 0, "types": 0, "sentences": 0},
  "richness": {"ttr": 0, "root_ttr": 0, "mattr": 0, "hapax_ratio": 0, "mean_sent_len": 0},
  "top_words": [{"w": "nation", "n": 0}],
  "collocations": [{"pair": ["civil","war"], "pmi": 0, "count": 0}],
  "sections": [
    {"i": 0, "sent_range": [0, 9], "text": "...", "compound_mean": 0,
     "pct_pos": 0, "pct_neg": 0}
  ],
  "entities": {
    "people": [{"text": "...", "n": 0}],
    "places": [{"text": "...", "n": 0}],
    "orgs": []
  },
  "noun_chunks": [{"text": "...", "n": 0}],
  "we_verbs": [{"lemma": "pledge", "n": 0}]
}
```
`public/data/index.json` lists all texts with headline metrics for the picker and comparison view.

## Frontend features (priority order)
1. Text picker + summary cards (richness metrics, with tooltips on what MATTR/TTR mean).
2. **Sentiment arc** chart by section; click a point to read that section.
3. People and places lists with counts; noun-phrase cloud or bar chart.
4. Collocations table.
5. Cross-speech comparison scatter (year vs MATTR, or year vs mean sentiment).
6. *(Stretch)* Pyodide "analyze your own text" tab, NLTK-only.

## Work packages for the build team

| # | Package | Depends on | Done when |
|---|---|---|---|
| A | Corpus prep: vendor texts, strip boilerplate, `manifest.json`, `SOURCES.md` | none | all texts load and are listed |
| B | `nltk_part.py` + tests | A | richness, top words, collocations, per-section VADER emitted |
| C | `spacy_part.py` + tests (including archaic-text cleanup rules) | A | entities, chunks, we-verbs emitted |
| D | `analyze.py` merge + JSON schema validation | B, C | JSON matches contract for every text |
| E | Frontend | D (use sample JSON from the contract to start early) | features 1 to 5 working |
| F | Netlify config + deploy + build-time budget check | D | green deploy, site loads data |
| G | *(Stretch)* Pyodide NLTK worker spike | none (parallel) | go/no-go memo on load size and UX |
| H | Report: architecture rationale, limitations, library division of labour | all | |

## Risks and mitigations

| Risk | Mitigation |
|---|---|
| Build fails on spaCy install or model download | Pin versions, use the wheel URL, test via `netlify build` locally or a preview deploy early |
| Yanked/changed spaCy release | Pin exact version; re-check PyPI before freezing |
| NER mistakes on archaic text | Normalisation and blocklist rules; document limitations |
| VADER skew on oratory | Disclose; offer per-section relative view |
| Build-time limits on free plans | Measure build duration; commit generated JSON as a fallback so deploys never need to rebuild it |
| Pyodide load too heavy | Keep it optional and lazy-loaded; gate behind a button |

## Open questions to resolve first
1. Which Netlify plan does the team have (credit-based vs legacy)? It affects build minutes and any limits.
2. Does the instructor accept build-time NLP as "in the app", or must spaCy run on user input at runtime? **Ask early.** Answer drives whether we need the external-host fallback.
3. Speeches only, or add a lyrics mode (public-domain hymns/folk songs)?
4. Frontend stack preference: plain JS + a chart library, or a Vite/React app?
