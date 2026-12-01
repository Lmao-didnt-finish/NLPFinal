# NLTK tokenizers

**Sources**
- https://www.nltk.org/api/nltk.tokenize.html
- https://www.nltk.org/howto/tokenize.html

## Key facts
- `sent_tokenize(text, language='english')` returns a sentence-tokenized copy using `PunktSentenceTokenizer`.
- `word_tokenize(text, language='english', preserve_line=False)` uses an improved `TreebankWordTokenizer` with `PunktSentenceTokenizer`; `preserve_line` controls whether text is sentence-split first.
- The page says only that the tokenizer 'requires the Punkt sentence tokenization models to be installed'.
- Other tokenizers listed: `RegexpTokenizer`, `WhitespaceTokenizer`, `WordPunctTokenizer`, `TweetTokenizer`, `NLTKWordTokenizer`, `MWETokenizer`, `ToktokTokenizer`, `TextTilingTokenizer`, `SyllableTokenizer`.
- Background: current NLTK looks for the `punkt_tab` data package (older versions used pickled `punkt`).

## How we use it in this project
- Use `sent_tokenize` + `word_tokenize` in `nltk_part.py`; keep alphabetic lowercase tokens for stats.
- Vendor `punkt_tab` and set `NLTK_DATA`.

**Verification:** Mixed. Fetched on 30 Nov 2026: function signatures and tokenizer class list. Background (unverified): the name `punkt_tab`.
