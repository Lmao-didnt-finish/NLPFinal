# Vocabulary richness metrics (implemented on NLTK tokens)

**Sources**
- https://www.nltk.org/api/nltk.probability.html (FreqDist N, B, hapaxes)
- Background reading: Covington & McFall (2010), 'Cutting the Gordian Knot: The Moving-Average Type-Token Ratio (MATTR)', Journal of Quantitative Linguistics

## Key facts
- NLTK has no ready-made lexical-diversity function; build on `FreqDist`.
- TTR = B / N. Root TTR (Guiraud) = B / sqrt(N). Hapax ratio = len(hapaxes) / N. MATTR = mean TTR over every window of w consecutive tokens (w = 50 here).
- TTR falls as text length grows, so compare texts only with a length-robust metric (MATTR) and show token counts.

## How we use it in this project
- Headline metric: MATTR (window 50), plus root TTR and hapax ratio.
- Fallback to plain TTR when tokens < window and flag it.

**Verification:** Mixed. Fetched on 30 Nov 2026: FreqDist method meanings. Background (unverified): metric definitions and the MATTR citation, which come from background knowledge.
