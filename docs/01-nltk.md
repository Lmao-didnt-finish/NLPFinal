# 01 · NLTK: what it does best for this app

**Role in the app:** vocabulary richness + sentiment by section (plus frequency and collocations).
**Status of snippets:** illustrative and **unverified**. They were not executed during research, so agents must test them.

## 1. Where NLTK is the right tool

| Task | NLTK API | Notes |
|---|---|---|
| Sentence split | `nltk.sent_tokenize` | Needs the `punkt_tab` data package (NLTK ≥ 3.8.2/3.9 replaced the pickled `punkt`). |
| Word tokenize | `nltk.word_tokenize` | Splits punctuation off; filter with `str.isalpha()`. |
| Stopwords | `nltk.corpus.stopwords.words("english")` | Data package: `stopwords`. Extend with archaic words (`shall`, `upon`, `thy`, `unto`) for old speeches. |
| Frequency | `nltk.FreqDist` | `.most_common(n)`, `.hapaxes()`, `.N()`, `.B()`. |
| Collocations | `BigramCollocationFinder.from_words`, `BigramAssocMeasures.pmi` / `.likelihood_ratio` | Use `apply_freq_filter(2)` and `apply_word_filter(stopword)` or the output is noise. |
| Sentiment | `nltk.sentiment.vader.SentimentIntensityAnalyzer` | Data package: `vader_lexicon`. Returns `neg/neu/pos/compound`. |
| Concordance | `nltk.Text(tokens).concordance(word)` | Optional "word in context" feature. |

## 2. Vocabulary richness: compute from NLTK primitives

NLTK has **no** built-in lexical-diversity function beyond `len(set(t))/len(t)`. Agents must implement the metrics themselves on NLTK tokens:

- **TTR** = types / tokens. Falls as text gets longer, so don't compare speeches of very different length with it.
- **Root TTR (Guiraud)** = types / √tokens. Less length-sensitive.
- **MATTR** (moving-average TTR, window ≈ 50 to 100). Best length-robust choice; custom code.
- **Hapax ratio** = `len(fd.hapaxes()) / fd.N()`.
- **Mean sentence length** and **mean word length**, as readability proxies.

Recommendation: report **MATTR + root TTR + hapax ratio** and explain why raw TTR misleads.

## 3. Sentiment by section

1. Segment the text into sections (see `03-dataset.md`; default is N equal sentence chunks).
2. Run VADER **per sentence** and take `compound`.
3. Aggregate per section (mean compound, plus % positive/negative sentences using the ±0.05 convention).
4. Emit one array per text for a line/area chart (the "sentiment arc").

```python
# Illustrative only (unverified)
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from nltk import sent_tokenize
sia = SentimentIntensityAnalyzer()
scores = [sia.polarity_scores(s)["compound"] for s in sent_tokenize(text)]
```

### VADER caveats (state these in the project report)
- VADER is tuned for **short modern social-media text**. Archaic or oratorical vocabulary is often absent from its lexicon, so scores skew toward neutral.
- Rhetoric is not mood. "We shall not fail" contains a negation word and scores oddly. Treat the arc as a *lexical-sentiment signal*, not ground truth.
- Do **not** compute compound scores on stopword-stripped text. VADER relies on negation and intensifiers.

## 4. Data packages needed

`punkt_tab`, `stopwords`, `vader_lexicon`, and (optionally) `inaugural`. Download with `python -m nltk.downloader -d ./nltk_data <pkg>` and set `NLTK_DATA` or `nltk.data.path.append(...)`.

**Build-reliability tip:** vendor the small data files into the repo (or cache them) so the Netlify build does not depend on network downloads succeeding.

## 5. NLTK in the browser (Pyodide)

`nltk` **is** a built-in Pyodide package (3.9.4 in Pyodide 314.0.8's package list). Data packages are not bundled and must be self-hosted as static files and mounted into Pyodide's virtual filesystem. See `04-netlify-capabilities.md`.

## 6. Not NLTK's job here

POS-aware lemmatization quality, named entities, noun chunks and dependency parsing are spaCy's job (`02-spacy.md`). NLTK's NE chunker needs extra data and is weaker; don't use it.

## Sources
- NLTK corpus docs: https://www.nltk.org/howto/corpus.html
- Pyodide package list (nltk 3.9.4): https://pyodide.org/en/314.0.8/usage/packages-in-pyodide.html
- Rest of this file: background knowledge of the NLTK API. Re-verify against https://www.nltk.org during implementation.
