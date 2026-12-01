# Speech & Lyrics Analyzer (NLP final project)

A static web app, deployed on **Netlify**, that analyzes public-domain speeches (and optionally pre-1931 lyrics) using **both NLTK and spaCy**.

## Locked decisions (do not reopen without the project lead)
1. Everything runs on Netlify. No outside servers, no Functions, no database.
2. **NLTK and spaCy run at build time** (Python, `scripts/analyze.py`) over the corpus and save **static JSON** in `site/data/`.
3. **NLTK also runs live in the browser with Pyodide** ("Analyze your own text"). spaCy does not (not available in Pyodide).
4. Why: Netlify Functions run only JS/TS/Go; Python runs only in the build. Details: `docs/04-netlify-capabilities.md`, `docs/05-architecture-recommendation.md`.

## Division of labour
| NLTK (badge "NLTK") | spaCy (badge "spaCy") |
|---|---|
| sentence/word tokens, stopwords, FreqDist, collocations | people, places, organisations (entities) |
| vocabulary richness (TTR, root TTR, MATTR, hapax) | noun phrases, lemmas |
| VADER sentiment by section | dependency insights ("we" + verb) |

`scripts/nltk_part.py` never imports spaCy; `scripts/spacy_part.py` never computes NLTK metrics.

## The team (11 subagents in `.claude/agents/`)
| Agent | Name | Model | Job |
|---|---|---|---|
| `orchestrator` | Atlas | opus | plans, delegates in parallel, enforces decisions |
| `meta-agent` | Sage | opus | audits the team, re-verifies facts |
| `nltk-expert` | Professor Punkt | sonnet | NLTK part |
| `spacy-expert` | Dash | sonnet | spaCy part |
| `corpus-curator` | Dewey | sonnet | texts, cleaning, licences |
| `pipeline-engineer` | Pip | sonnet | `analyze.py`, pinning, schema |
| `pyodide-engineer` | Wren | sonnet | NLTK in the browser |
| `frontend-engineer` | Iris | sonnet | static site, charts, Resources page |
| `netlify-engineer` | Skipper | haiku | `netlify.toml`, deploy |
| `test-engineer` | Murphy | sonnet | tests, parity, browser checks |
| `technical-writer` | Penny | sonnet | report, README, sources |

Names, personalities and model reasons: `docs/agent-brains.md`. Who owns which file: `docs/expert-roster.md`.

## How to work with the team
- Start with the orchestrator as the main session so it can delegate: `claude --agent orchestrator`. (Its `Agent(...)` allowlist only applies when it runs as the main thread.) Or mention `@agent-orchestrator`.
- Launch every expert whose inputs are ready in parallel; wait only on real dependencies.
- **Knowledge first:** every agent reads `knowledge/<agent>/README.md` and the relevant notes before answering, and cites them by path. Notes end with a `Verification:` line (fetched vs background).
- 50 project skills live in `.claude/skills/<name>/SKILL.md`; each agent preloads the ones it is primary for.
- Never claim code works unless it was run. Say "not run".

## Repo map
- `docs/` research and roster; `knowledge/<agent>/` sourced notes; `.claude/` agents and skills
- `scripts/` build pipeline; `schema/` JSON schema; `data/` corpus + manifest; `site/` static frontend; `tests/`
- `netlify.toml`, `requirements.txt`, `SOURCES.md`, `README.md`
