# The inaugural corpus and sectioning

**Sources**
- https://www.nltk.org/howto/corpus.html
- https://gutenberg.org/ebooks/925
- docs/03-dataset.md

## Key facts
- NLTK `inaugural`: file ids like `1789-Washington.txt`; `readme()` identifies it as the C-Span Inaugural Address Corpus; the docs example counts 152,901 words in the whole corpus.
- Gutenberg #925 'United States Presidents' Inaugural Speeches' lists copyright status 'Public domain in the USA' (project research, 30 Nov 2026).
- Speeches are oratory with archaic address; expect NER and VADER quirks.
- Sectioning default: N equal-sentence chunks.

## How we use it in this project
- `scripts/fetch_corpus.py` builds `data/raw/` from NLTK's `inaugural` at build time and writes `data/manifest.json`.

**Verification:** Mixed. Fetched on 30 Nov 2026: NLTK reader facts. Background (unverified): Gutenberg status (from earlier research page), rhetorical remarks.
