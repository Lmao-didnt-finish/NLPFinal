# Expert roster: agents needed to design, build, test and deploy the app

**Locked decisions (from the project lead):**
- Everything runs on Netlify. No outside servers.
- NLTK and spaCy run over the dataset in a **Python build step**; results are saved as **static JSON files**.
- NLTK also runs **live in the browser via Pyodide**. spaCy does not (not available in Pyodide; see `04-netlify-capabilities.md`).
- No Netlify Functions, Edge Functions, Netlify Server, database or backend roles are needed, so none are on this roster.

## 1. The roster (11 agents)

| Code | Agent | One-line job description |
|---|---|---|
| **ORC** | Orchestrator | Breaks the project into tasks, assigns them to agents, enforces the work-package order and the JSON contract, and resolves conflicts and blockers. |
| **META** | Meta agent | Watches the team itself: audits agent outputs against the docs and locked decisions, spots gaps, overlaps and drift, and tunes roles, prompts and handoffs. |
| **NLTK** | NLTK expert | Owns all NLTK work: tokenizing, stopwords, frequency, collocations, vocabulary-richness metrics and per-section VADER sentiment, in a form that runs in both the build and Pyodide. |
| **SPACY** | spaCy expert | Owns all spaCy work: people, places, noun phrases, lemmas and dependency insights, including cleanup rules for archaic speech. |
| **CORP** | Corpus & licensing curator | Selects, cleans and sections the public-domain texts, strips boilerplate, and records provenance and license notes. |
| **PIPE** | Build-pipeline engineer | Writes the Python build orchestration (`analyze.py`) that merges NLTK and spaCy output into schema-valid JSON, with pinned dependencies. |
| **PYO** | Pyodide / browser-NLP engineer | Runs the NLTK code live in the browser: Web Worker, self-hosted Pyodide and NLTK data, loading states, and result parity with the build. |
| **FE** | Frontend & data-viz engineer | Builds the static site: text picker, sentiment arc, entity and noun-phrase views, comparison view, the live-analysis tab, accessibility and responsive layout. |
| **NET** | Netlify build & deploy engineer | Owns `netlify.toml`, the Python-then-frontend build command, build-time budget, headers and caching, deploy previews and production deploy. |
| **QA** | Test & verification engineer | Tests the Python code, validates JSON against the schema, runs browser tests, and proves build-vs-browser NLTK parity. |
| **DOC** | Technical writer / report author | Writes the project report, `SOURCES.md` and the limitations section, and keeps `docs/` current with what was actually built. |

### Why these roles and not others
- **Two library experts, kept separate:** the assignment requires NLTK and spaCy to be used distinctly. Each expert guards its own library's boundary.
- **PIPE is separate from NLTK/SPACY:** the experts write the analysis functions; PIPE wires them together, validates the schema and makes the build deterministic.
- **PYO is separate from NLTK:** running NLTK in WebAssembly has its own problems (data files, load size, worker threading) that are not NLP problems.
- **No backend, DevOps, database or security roles:** with a static site and a build step there is nothing for them to own. Security basics (pinned scripts, no secrets) fall under NET.

## 2. Ownership map (who edits what)

| Path / artifact | Owner | Reviewers |
|---|---|---|
| `data/raw/`, `data/manifest.json`, `SOURCES.md` | CORP | DOC, META |
| `scripts/nltk_part.py` (pure NLTK; **no spaCy import**) | NLTK | PYO, QA |
| `scripts/spacy_part.py` | SPACY | QA |
| `scripts/analyze.py`, `requirements.txt`, JSON schema | PIPE | NLTK, SPACY, NET, QA |
| Pyodide worker, self-hosted runtime and NLTK data | PYO | NLTK, FE, QA |
| `site/` (HTML/JS/CSS, charts) | FE | QA, DOC |
| `netlify.toml`, headers, deploy config | NET | PIPE, PYO |
| Tests and CI-style checks | QA | all |
| `docs/`, project report | DOC | META, ORC |
| Task board, work-package order | ORC | META |

**Design rule to validate early:** `nltk_part.py` is written as plain NLTK-only Python so the *same file* can be shipped as a static asset and executed in Pyodide. That gives one source of truth for the build and the browser, and it makes parity testing meaningful. If it proves impossible, PYO documents why and the team accepts a thin duplicate.

## 3. Skills and who shares them

Legend: **Primary** = must be able to do this independently. **Supporting** = needs working knowledge to review or integrate.

### A. NLP skills
| Skill | Primary | Supporting |
|---|---|---|
| NLTK tokenization, sentence splitting, `punkt_tab` data handling | NLTK | PYO, QA |
| Stopword handling, including custom archaic stopwords | NLTK | SPACY, CORP |
| `FreqDist`, hapaxes, top-word extraction | NLTK | QA |
| Collocations (PMI / likelihood ratio, frequency and word filters) | NLTK | QA |
| Vocabulary-richness metrics (TTR, root TTR, MATTR, hapax ratio) and their length-sensitivity | NLTK | FE, DOC, QA |
| VADER sentiment, per-sentence scoring and per-section aggregation, plus its limits on oratory | NLTK | FE, DOC, META |
| spaCy pipeline loading, model choice (`sm` vs `md`), component handling | SPACY | PIPE, NET |
| Named entity extraction and label mapping (PERSON, GPE, LOC, FAC, ORG, NORP) | SPACY | QA, DOC |
| Entity normalisation, `EntityRuler` or blocklist rules for historical text | SPACY | CORP, QA |
| Noun-chunk extraction, lemma-based counting, POS filtering | SPACY | QA |
| Dependency-parse analysis (e.g., "we + verb" patterns) | SPACY | DOC |
| Clean NLTK/spaCy division of labour (which library owns which output) | NLTK, SPACY | ORC, META, PIPE, DOC |
| Rhetorical and historical context (to judge whether results make sense) | CORP | NLTK, SPACY, DOC |

### B. Data skills
| Skill | Primary | Supporting |
|---|---|---|
| Public-domain and copyright reasoning (Gutenberg terms, 95-year rule, U.S. government works) | CORP | DOC, META |
| Text cleaning (boilerplate stripping, encoding, whitespace) | CORP | NLTK |
| Sectioning strategy (equal-sentence chunks vs paragraphs) | CORP | NLTK, FE |
| Provenance and manifest keeping | CORP | DOC |
| JSON schema design and validation | PIPE | QA, FE, NLTK, SPACY, ORC |
| Reproducible, deterministic outputs (stable ordering, fixed seeds, pinned versions) | PIPE | QA, NET |

### C. Python build skills
| Skill | Primary | Supporting |
|---|---|---|
| Python packaging, `requirements.txt`, version pinning, checking for yanked releases | PIPE | NET, SPACY, NLTK |
| Installing a spaCy model as a pip wheel dependency | PIPE | SPACY, NET |
| Vendoring NLTK data and setting `NLTK_DATA` for offline, reliable builds | PIPE | NLTK, NET |
| Performance and memory profiling of the build | PIPE | NET, SPACY |
| Writing pytest tests for NLP functions | QA | NLTK, SPACY, PIPE |

### D. Netlify and deployment skills
| Skill | Primary | Supporting |
|---|---|---|
| `netlify.toml`: build command, `PYTHON_VERSION`, publish directory, env vars | NET | PIPE |
| Netlify's real runtime boundaries (build-time Python yes; Functions JS/TS/Go only; Server Node-only; Pyodide limits) | NET | ORC, META, PYO, PIPE, DOC |
| Build-time limits and fallback plan (e.g., commit generated JSON if the build is too slow) | NET | PIPE, ORC |
| Deploy previews, rollbacks, production deploy checks | NET | QA |
| HTTP headers, caching, MIME types for `.wasm`, `.json`, `.py` and data assets | NET | PYO, FE |
| Supply-chain hygiene: pinned CDN script versions, self-hosted runtime | NET | PYO, FE |

### E. Browser and Pyodide skills
| Skill | Primary | Supporting |
|---|---|---|
| Loading Pyodide, `loadPackage('nltk')`, `micropip` limits | PYO | NLTK, NET |
| Mounting self-hosted NLTK data into Pyodide's virtual filesystem and setting `nltk.data.path` | PYO | NLTK |
| Web Worker messaging so the UI never freezes | PYO | FE |
| Lazy loading, progress UI, first-load size budgeting | PYO | FE, NET |
| Build-vs-browser parity testing (same text in, same NLTK numbers out) | QA | PYO, NLTK |
| Clear UX messaging that the live tab is NLTK-only | FE | PYO, DOC |

### F. Frontend skills
| Skill | Primary | Supporting |
|---|---|---|
| Static HTML/CSS/JS (framework optional), loading JSON | FE | PIPE |
| Charting (line/area for sentiment arc, bars, scatter for comparison) | FE | NLTK |
| Data-viz literacy (honest axes, explaining MATTR vs TTR, uncertainty notes) | FE | NLTK, DOC |
| Accessibility (keyboard, contrast, text alternatives for charts) | FE | QA |
| Responsive layout | FE | QA |
| Browser testing | QA | FE |

### G. Coordination, quality and communication skills
| Skill | Primary | Supporting |
|---|---|---|
| Task decomposition, dependency ordering, and handoff definition | ORC | all |
| Enforcing locked decisions and the JSON contract | ORC | META, PIPE |
| Auditing agent output for hallucinated facts, unverified claims and scope drift | META | ORC, QA, DOC |
| Role and prompt tuning, spotting skill gaps or overlaps in the team | META | ORC |
| Re-verifying fast-changing facts (Netlify limits, spaCy releases, Pyodide package list) | META | NET, PIPE, PYO |
| Technical writing for an academic report | DOC | META |
| Documenting limitations honestly (VADER on oratory, NER on archaic text, NLTK-only live tab) | DOC | NLTK, SPACY |
| Citing sources and licenses | DOC | CORP |

## 4. Skill-sharing hot spots (where handoffs break)

| Shared skill | Who shares it | Why it matters |
|---|---|---|
| Clean NLTK/spaCy division | NLTK, SPACY, PIPE, ORC, META, DOC | The rubric needs both used distinctly; blurred ownership causes duplicate or missing outputs. |
| JSON contract | PIPE, FE, QA, NLTK, SPACY, ORC | A change in one place breaks the site or tests. Only PIPE edits the schema, and ORC approves changes. |
| NLTK data and versions | NLTK, PIPE, PYO, NET | Build and browser must use compatible NLTK data. Pyodide's NLTK version is fixed by its package list (3.9.4 in 314.0.8), so **pin the build's NLTK to match** for parity. |
| Netlify runtime boundaries | NET, ORC, META, PYO, PIPE, DOC | Prevents anyone proposing Functions-based Python or browser spaCy. |
| Archaic-text handling | SPACY, CORP, NLTK, QA | Stopwords, entity cleanup and VADER skew all come from the same corpus quirk. |

## 5. Suggested activation order
1. **ORC + META:** confirm locked decisions, task board and JSON contract draft.
2. **CORP:** corpus ready. **PYO** starts a load-size spike in parallel.
3. **NLTK and SPACY** in parallel, with **QA** writing tests alongside.
4. **PIPE:** merge and validate. **FE** starts with sample JSON from the contract.
5. **NET:** first preview deploy as early as possible. Don't wait until the end.
6. **PYO:** parity result. **QA:** full verification. **DOC:** report. **META:** final audit.

## 6. Caveat
Role count and sizing is a judgement call. If the team must be smaller, the safest merges are **CORP + DOC** and **NET + PIPE**. Do **not** merge NLTK with SPACY, or PYO with FE.
