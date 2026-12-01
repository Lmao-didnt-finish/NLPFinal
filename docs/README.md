# Speech & Lyrics Analyzer: research docs (NLP final project)

Context pack for the team of agents building the app. Research date: **Nov 30, 2026**.

## Index

| File | Topic |
|---|---|
| [01-nltk.md](01-nltk.md) | What NLTK does best: tokenizing, stopwords, VADER sentiment, frequency, collocations, richness metrics |
| [02-spacy.md](02-spacy.md) | What spaCy does best: entities, noun chunks, lemmas, dependency parsing, plus install and pitfalls |
| [03-dataset.md](03-dataset.md) | Free public-domain corpus (inaugural addresses), licensing, section strategy |
| [04-netlify-capabilities.md](04-netlify-capabilities.md) | Exactly what Netlify can and cannot run: build-time Python, Functions, Server, Pyodide |
| [05-architecture-recommendation.md](05-architecture-recommendation.md) | Recommended architecture, JSON contract, repo layout, work packages, risks |
| [expert-roster.md](expert-roster.md) | The 11 expert agents (incl. NLTK, spaCy, orchestrator, meta), one-line jobs, ownership map, shared-skills tables |

## Key findings (read these first)

1. **Netlify Functions cannot run Python.** They support TypeScript, JavaScript, and Go only. Netlify Server (Early Access) is Node.js only.
2. **Netlify's build step can run Python** (Ubuntu 24.04 image; set the version with `PYTHON_VERSION`, `runtime.txt`, or `Pipfile`).
3. **Pyodide includes NLTK (3.9.4) but not spaCy.** spaCy in the browser exists only as community experiments.
4. **Recommended architecture:** run **both NLTK and spaCy in one Python pipeline at build time**, emit JSON, serve a static frontend on Netlify. Optionally add a Pyodide tab for NLTK-only analysis of pasted text.
5. **Corpus:** NLTK's `inaugural` corpus (or Project Gutenberg #925, public domain in the USA). Headline demos use older addresses (Washington, Jefferson, Lincoln, FDR).
6. **spaCy pin warning:** 3.8.20 (Nov 21, 2026) is marked yanked on PyPI. Pin a different 3.8.x.

## Division of labour (one line)

**NLTK** = counting, richness, sentiment, collocations. **spaCy** = people, places, noun phrases, lemmas, syntax.

## Confidence and verification

- **Verified this session (web sources):** Netlify language support and limits, Netlify build Python config, Netlify Server scope, Pyodide package list, spaCy PyPI status, corpus identity and Gutenberg #925 status.
- **Not verified:** all code snippets (NLTK and spaCy were not installed in the research sandbox, and it had no network access). The Pyodide first-load size and NLTK-data workflow are from general knowledge and need a spike. The spaCy model wheel URL pattern is from memory. Test it.
- Netlify docs and limits change often, so re-check the pages listed under each file's **Sources** before freezing the design.

## Decisions needed from the team/instructor
See "Open questions" at the bottom of [05-architecture-recommendation.md](05-architecture-recommendation.md). The most important is whether build-time NLP counts as "in the app" for grading.

## Build status files
- `agent-brains.md`: agent names, personalities, models.
- `../CLAUDE.md`: team overview and rules. `../README.md`: architecture, deploy steps, verification status.
