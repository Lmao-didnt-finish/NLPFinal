# Knowledge for `meta-agent`

Focus: auditing the team, tuning prompts, re-verifying facts.

**Rule:** read this index and every relevant note BEFORE answering. Each note ends with a `Verification:` line saying what was fetched from the official page and what is background knowledge. Cite notes by path.

| Note | Topic | Verification (short) |
|---|---|---|
| [claude-code-agents-and-skills.md](claude-code-agents-and-skills.md) | Claude Code subagents and skills (how this team is wired) | Fetched from the official docs earlier in this project (session of 30 Nov 2026); not re-fe |
| [team-and-architecture.md](team-and-architecture.md) | Team, locked decisions and work packages (orchestrator quick reference) | Project documents in this repo; no external fetch. |
| [functions-and-limits.md](functions-and-limits.md) | Netlify runtimes and limits | From the project's earlier research (docs/04-netlify-capabilities.md, fetched 30 Nov 2026) |
| [requirements-and-models.md](requirements-and-models.md) | Pinning dependencies and installing the spaCy model | Mixed. Fetched on 30 Nov 2026: Pyodide's NLTK version and earlier PyPI check. Background ( |
| [loading-packages.md](loading-packages.md) | Pyodide: loading packages | Fetched from the official page(s) on 30 Nov 2026. The package-list statement comes from th |

Notes are written from official documentation pages fetched on 30 Nov 2026. If a page could not be fetched, the note says so. Update the `Verification:` line whenever you re-check a fact.
