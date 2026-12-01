# NLTK FreqDist

**Sources**
- https://www.nltk.org/api/nltk.probability.html

## Key facts
- `FreqDist` subclasses `Counter` and records how often each sample occurs. Constructor `FreqDist(samples=None)`.
- `N()` = total outcomes recorded; `B()` = number of distinct samples with count > 0 (same as `len(fd)`); `hapaxes()` = samples occurring exactly once; `freq(sample)` = count / `N()`; `max()` = sample with highest count (ties arbitrary).
- `most_common()` is inherited from `Counter` (not documented on this page).
- `update()` and `setdefault()` invalidate the cached `N` value.

## How we use it in this project
- Types = `fd.B()`, tokens = `fd.N()`, hapax ratio = `len(fd.hapaxes()) / fd.N()`.
- Sort `most_common` ties by word for deterministic JSON.

**Verification:** Fetched from the official page(s) on 30 Nov 2026.
