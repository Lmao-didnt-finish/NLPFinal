---
name: rhetorical-historical-context
description: "Use when judging whether NLP results on speeches or hymns make sense given the period, genre and rhetoric."
---

# rhetorical-historical-context

**Primary:** corpus-curator  |  **Supporting:** nltk-expert, spacy-expert, technical-writer

- Inaugural addresses are oratory: periodic sentences, apostrophe, archaic address ('Fellow-Citizens'), references to Providence.
- Expect entity errors (titles as persons, 'the Union' as GPE vs ORG) and VADER skew toward neutral.
- Sanity-check: Lincoln 1865 should look more solemn than Reagan 1981; if every speech has the same arc, suspect the pipeline.
- Report plausibility findings to the technical writer for the limitations section.

**Read first:** `knowledge/corpus-curator/inaugural-corpus.md` (the sourced note behind this skill; check its `Verification:` line).
