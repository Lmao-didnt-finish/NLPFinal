# NLTK collocations

**Sources**
- https://www.nltk.org/api/nltk.collocations.html
- https://www.nltk.org/howto/collocations.html

## Key facts
- `BigramCollocationFinder(word_fd, bigram_fd, window_size=2)`; `BigramCollocationFinder.from_words(words, window_size=2)` builds a finder for all bigrams; with `window_size > 2` it counts non-contiguous bigrams (Church & Hanks 1990).
- `score_ngram(score_fn, w1, w2)` scores one bigram. Standard association measures live in `bigram_measures` / `trigram_measures`.
- Background (not on the fetched page): `apply_freq_filter(n)`, `apply_word_filter(fn)`, `nbest(measure, k)`, `score_ngrams(measure)`; `BigramAssocMeasures` has `pmi`, `likelihood_ratio`, `chi_sq`, `student_t`, `raw_freq`. See the howto page for examples.

## How we use it in this project
- Filter by frequency >= 2 and drop stopwords/short words before ranking.
- Rank with `likelihood_ratio` (PMI over-rewards rare pairs).

**Verification:** Mixed. Fetched on 30 Nov 2026: class, `from_words`, `score_ngram`. Background (unverified): filter methods, nbest and measure names; verify with the howto page.
