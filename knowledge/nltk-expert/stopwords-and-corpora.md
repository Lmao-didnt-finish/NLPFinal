# NLTK corpora: stopwords and inaugural

**Sources**
- https://www.nltk.org/howto/corpus.html
- https://www.nltk.org/data.html

## Key facts
- Importing `nltk.corpus` creates reader instances, e.g. `nltk.corpus.inaugural`; many readers are lazy stream views.
- `stopwords.fileids()` returns language names (arabic, danish, english, french, ...); `stopwords.words(language)` returns that language's list. The page example uses `sorted(stopwords.words('portuguese'))`.
- `inaugural` is a `PlaintextCorpusReader` over `corpora/inaugural`; file ids look like `1789-Washington.txt`; `raw()` returns text, `words()` tokens, `sents()` sentences, `paras()` paragraphs; `readme()` begins 'C-Span Inaugural Address Corpus'.
- `words()` with no arguments loads the whole corpus: 152,901 words in the docs example.
- Background: English stopword set is a few hundred words; it lacks archaic words (thy, unto, hath).

## How we use it in this project
- `set(stopwords.words('english')) | ARCHAIC_STOPWORDS` for frequency lists only.
- Read `inaugural.fileids()` to build the corpus in `scripts/fetch_corpus.py`.

**Verification:** Mixed. Fetched on 30 Nov 2026: corpus reader behaviour, file naming, inaugural and stopwords API. Background (unverified): stopword list size and archaic gaps.
