---
name: nltk-stopwords
description: "Use when removing or extending English stopwords (including archaic words like thy, unto, shall) for NLTK frequency work."
---

# nltk-stopwords

**Primary:** nltk-expert  |  **Supporting:** spacy-expert, corpus-curator

- List: `from nltk.corpus import stopwords; set(stopwords.words('english'))` (data package `stopwords`).
- Extend with an archaic/oratory list kept in ONE constant (e.g. thy, thee, thou, unto, upon, shall, hath, doth, ye) and document each addition.
- Remove stopwords only for frequency lists and collocations. Never before VADER (it needs negations and intensifiers).
- Do not remove stopwords before computing richness metrics (TTR/MATTR use all alphabetic tokens).

**Read first:** `knowledge/nltk-expert/stopwords-and-corpora.md` (the sourced note behind this skill; check its `Verification:` line).
