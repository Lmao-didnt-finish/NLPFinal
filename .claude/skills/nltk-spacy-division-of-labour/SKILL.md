---
name: nltk-spacy-division-of-labour
description: "Use whenever deciding which library produces an output, to keep NLTK and spaCy clearly separate and both visible in the app."
---

# nltk-spacy-division-of-labour

**Primary:** nltk-expert, spacy-expert, orchestrator  |  **Supporting:** pipeline-engineer, meta-agent, technical-writer

- NLTK owns: sentence/word tokenization for stats, stopwords, FreqDist, collocations, richness metrics, VADER by section.
- spaCy owns: named entities, noun chunks, lemmas, POS, dependency insights.
- `nltk_part.py` must not import spaCy; `spacy_part.py` must not compute NLTK metrics. `analyze.py` merges both.
- Every UI panel shows an NLTK or spaCy badge. If an output could come from either, NLTK keeps it unless it needs a parse or model.
- The rubric rewards distinct, visible use of both. Blurred ownership is a defect.

**Read first:** `docs/02-spacy.md` (the sourced note behind this skill; check its `Verification:` line).
