---
name: charting-sentiment-arc
description: "Use when drawing the sentiment-by-section arc and other charts, with click-to-read sections."
---

# charting-sentiment-arc

**Primary:** frontend-engineer  |  **Supporting:** nltk-expert

- Line chart: x = section index, y = mean compound (-1..1) with a zero baseline; click a point to show that section's text.
- Hand-drawn SVG avoids a dependency; if a library is used, pin its exact version.
- Add a second series or toggle for % positive / % negative if useful.

**Read first:** `docs/01-nltk.md` (the sourced note behind this skill; check its `Verification:` line).
