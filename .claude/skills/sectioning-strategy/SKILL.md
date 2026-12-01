---
name: sectioning-strategy
description: "Use when splitting a text into sections for sentiment-by-section (equal-sentence chunks vs paragraphs)."
---

# sectioning-strategy

**Primary:** corpus-curator  |  **Supporting:** nltk-expert, frontend-engineer

- Default: NLTK sentence split, then N equal-sentence chunks (N = min(10, sentences // 5), at least 1).
- Paragraph sections only if blank-line paragraphs are reliable in that file (check first).
- Store `sent_range` and the section text in the JSON so the UI can show the text on click.
- Chunk boundaries must be deterministic: divmod distribution, remainder spread over the first sections.

**Read first:** `knowledge/corpus-curator/inaugural-corpus.md` (the sourced note behind this skill; check its `Verification:` line).
