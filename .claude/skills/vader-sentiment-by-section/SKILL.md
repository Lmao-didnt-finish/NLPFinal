---
name: vader-sentiment-by-section
description: "Use when scoring sentiment with NLTK VADER per sentence and aggregating by section for a sentiment arc."
---

# vader-sentiment-by-section

**Primary:** nltk-expert  |  **Supporting:** frontend-engineer, technical-writer, meta-agent

- `from nltk.sentiment.vader import SentimentIntensityAnalyzer`; `SentimentIntensityAnalyzer().polarity_scores(sentence)` gives neg/neu/pos/compound (compound is normalised to -1..1).
- Score each sentence on its ORIGINAL text (no stopword removal, keep case and punctuation: VADER uses capitalisation, negation and boosters).
- Section = chunk of consecutive sentences (see sectioning-strategy). Emit mean compound and % positive / % negative using the conventional +/-0.05 thresholds.
- Limits to state in the UI: VADER was built for modern social-media text, so oratory and archaic words skew neutral; the arc is a lexical signal, not a mood reading.
- Needs the `vader_lexicon` data package.

**Read first:** `knowledge/nltk-expert/vader.md` (the sourced note behind this skill; check its `Verification:` line).
