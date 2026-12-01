---
name: text-cleaning
description: "Use when cleaning raw text: strip boilerplate, fix encoding and whitespace, keep paragraph breaks."
---

# text-cleaning

**Primary:** corpus-curator  |  **Supporting:** nltk-expert

- Read files as UTF-8; normalise curly quotes and dashes only if documented; collapse runs of spaces, keep blank lines (paragraph breaks).
- Gutenberg: cut everything outside the `*** START` / `*** END` markers, then drop remaining Gutenberg mentions.
- NLTK inaugural: texts already plain; still strip the leading header line if present.
- Never edit wording. Cleaning must be reproducible by script (`scripts/fetch_corpus.py`), never by hand.

**Read first:** `knowledge/corpus-curator/inaugural-corpus.md` (the sourced note behind this skill; check its `Verification:` line).
