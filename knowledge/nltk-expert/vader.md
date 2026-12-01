# NLTK VADER sentiment

**Sources**
- https://www.nltk.org/api/nltk.sentiment.vader.html
- https://www.nltk.org/howto/sentiment.html

## Key facts
- `SentimentIntensityAnalyzer(lexicon_file='sentiment/vader_lexicon.zip/vader_lexicon/vader_lexicon.txt')`: the lexicon is read from `vader_lexicon.zip` inside the `sentiment` data folder.
- `normalize(score, alpha=15)` scales a score into -1..1.
- Negation: the `NEGATE` set includes 'not', 'never', 'without', 'despite' and contractions; `N_SCALAR` = -0.74. Boosters/dampeners: `BOOSTER_DICT` (e.g. 'very' +0.293, 'slightly' -0.293).
- 'Hashtags are not taken into consideration.'
- Citation: Hutto, C.J. & Gilbert, E.E. (2014). VADER: A Parsimonious Rule-based Model for Sentiment Analysis of Social Media Text. ICWSM-14.
- Background: `polarity_scores(text)` returns a dict with `neg`, `neu`, `pos`, `compound`; +/-0.05 compound thresholds are the common convention. The fetched page did not list these keys.

## How we use it in this project
- Score each sentence with original text; aggregate by section; disclose that VADER targets modern social-media text.

**Verification:** Mixed. Fetched on 30 Nov 2026: constructor, normalise, negation and booster constants, citation. Background (unverified): return keys and the 0.05 convention.
