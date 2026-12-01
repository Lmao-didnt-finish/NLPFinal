---
name: nltk-tokenization
description: "Use when splitting text into sentences or words with NLTK (sent_tokenize, word_tokenize) or handling punkt_tab data."
---

# nltk-tokenization

**Primary:** nltk-expert  |  **Supporting:** pyodide-engineer, test-engineer

- Sentences: `nltk.sent_tokenize(text, language='english')`. Words: `nltk.word_tokenize(text, language='english', preserve_line=False)`.
- Both need the Punkt data package. Current NLTK uses `punkt_tab`; vendor it and set `NLTK_DATA` instead of calling `nltk.download()` at runtime.
- For richness stats keep only alphabetic tokens, lowercased: `[t.lower() for t in tokens if t.isalpha()]`. State this rule once, in `nltk_part.py`, so build and browser agree.
- Keep tokenization in NLTK. spaCy tokenizes separately for its own work; never mix the two token lists in one metric.
- Same file runs in Pyodide: no spaCy import, no file paths outside `NLTK_DATA`.

**Read first:** `knowledge/nltk-expert/tokenizers.md` (the sourced note behind this skill; check its `Verification:` line).
