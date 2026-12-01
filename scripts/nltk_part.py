"""NLTK half of the Speech & Lyrics Analyzer.

Pure NLTK + stdlib on purpose: this exact file runs at build time (Python) AND in the
browser (Pyodide). It must never import spaCy. See CLAUDE.md "Division of labour".

Outputs: sentence/word tokens, stopword-filtered top words, bigram collocations,
vocabulary-richness metrics (TTR, root TTR, MATTR, hapax ratio) and VADER sentiment by section.
"""
import json
import math
from collections import Counter

MATTR_WINDOW = 50
TOP_WORDS = 25
TOP_COLLOCATIONS = 15
POS_THRESHOLD = 0.05   # conventional VADER compound thresholds
NEG_THRESHOLD = -0.05

# Archaic / oratory words that the English stopword list lacks (documented, one place).
ARCHAIC_STOPWORDS = {
    "thy", "thee", "thou", "thine", "unto", "upon", "shall", "hath", "doth", "ye",
    "hence", "thus", "whereby", "wherein", "whilst", "hitherto", "thereof", "herein",
    "may", "must", "will", "us", "let", "every", "also", "one", "make", "made",
}


def set_data_path(path):
    """Tell NLTK where its data lives (build: data/nltk_data, browser: /nltk_data)."""
    import nltk
    if path not in nltk.data.path:
        nltk.data.path.insert(0, path)


def stopword_set():
    from nltk.corpus import stopwords
    return set(stopwords.words("english")) | ARCHAIC_STOPWORDS


def is_word(tok):
    """Keep alphabetic words, allowing inner hyphens/apostrophes ('Fellow-Citizens')."""
    if not tok or tok in ("n't", "'s"):
        return False
    if tok[0] in "-'’" or tok[-1] in "-'’":
        return False
    return any(c.isalpha() for c in tok) and all(c.isalpha() or c in "-'’" for c in tok)


def split_sentences(text):
    from nltk.tokenize import sent_tokenize
    text = " ".join(text.split())  # collapse whitespace/newlines
    return [s for s in sent_tokenize(text) if s.strip()]


def tokenize_words(sentences):
    """Lowercased word tokens across all sentences (punctuation and numbers dropped)."""
    from nltk.tokenize import word_tokenize
    out = []
    for s in sentences:
        out.extend(t.lower() for t in word_tokenize(s, preserve_line=True) if is_word(t))
    return out


def mattr(words, window=MATTR_WINDOW):
    """Moving-average type-token ratio. Falls back to plain TTR if the text is shorter than the window."""
    n = len(words)
    if n == 0:
        return 0.0
    if n <= window:
        return len(set(words)) / n
    counts = Counter(words[:window])
    total = len(counts) / window
    windows = 1
    for i in range(window, n):
        old = words[i - window]
        counts[old] -= 1
        if counts[old] == 0:
            del counts[old]
        counts[words[i]] += 1
        total += len(counts) / window
        windows += 1
    return total / windows


def richness(words, n_sentences):
    from nltk import FreqDist
    fd = FreqDist(words)
    n, types = fd.N(), fd.B()
    if n == 0:
        return {"ttr": 0.0, "root_ttr": 0.0, "mattr": 0.0, "hapax_ratio": 0.0,
                "mean_sent_len": 0.0, "mean_word_len": 0.0, "mattr_window": MATTR_WINDOW,
                "mattr_is_plain_ttr": True}
    return {
        "ttr": types / n,
        "root_ttr": types / math.sqrt(n),
        "mattr": mattr(words),
        "hapax_ratio": len(fd.hapaxes()) / n,
        "mean_sent_len": n / max(n_sentences, 1),
        "mean_word_len": sum(len(w) for w in words) / n,
        "mattr_window": MATTR_WINDOW,
        "mattr_is_plain_ttr": n <= MATTR_WINDOW,
    }


def top_words(words, stop, k=TOP_WORDS):
    from nltk import FreqDist
    fd = FreqDist(w for w in words if w not in stop and len(w) > 2)
    ranked = sorted(fd.items(), key=lambda kv: (-kv[1], kv[0]))[:k]
    return [{"w": w, "n": c} for w, c in ranked]


def collocations(words, stop, k=TOP_COLLOCATIONS):
    """Bigram collocations ranked by likelihood ratio (PMI over-rewards rare pairs)."""
    from nltk.collocations import BigramAssocMeasures, BigramCollocationFinder
    finder = BigramCollocationFinder.from_words(words)
    finder.apply_freq_filter(2)
    finder.apply_word_filter(lambda w: w in stop or len(w) < 3)
    measures = BigramAssocMeasures()
    scored = finder.score_ngrams(measures.likelihood_ratio)
    rows = [{"pair": list(p), "score": round(s, 4), "count": finder.ngram_fd[p]} for p, s in scored]
    rows.sort(key=lambda r: (-r["score"], r["pair"]))
    return rows[:k]


def make_sia():
    """VADER analyzer. Falls back to an unzipped lexicon path (used by the browser copy)."""
    from nltk.sentiment.vader import SentimentIntensityAnalyzer
    try:
        return SentimentIntensityAnalyzer()
    except LookupError:
        return SentimentIntensityAnalyzer(lexicon_file="sentiment/vader_lexicon/vader_lexicon.txt")


def default_n_sections(n_sentences):
    return max(1, min(10, n_sentences // 5))


def section_bounds(n_items, n_sections):
    """Deterministic equal chunks; remainder spread over the first sections. Returns [(start, end_exclusive)]."""
    n_sections = max(1, min(n_sections, n_items)) if n_items else 1
    size, extra = divmod(n_items, n_sections)
    bounds, start = [], 0
    for i in range(n_sections):
        end = start + size + (1 if i < extra else 0)
        bounds.append((start, end))
        start = end
    return bounds


def sentiment_by_section(sentences, n_sections=None, sia=None):
    """VADER on each ORIGINAL sentence (no stopword removal), aggregated per section."""
    sia = sia or make_sia()
    scores = [sia.polarity_scores(s)["compound"] for s in sentences]
    n_sections = n_sections or default_n_sections(len(sentences))
    sections = []
    for i, (a, b) in enumerate(section_bounds(len(sentences), n_sections)):
        chunk = scores[a:b]
        if not chunk:
            continue
        sections.append({
            "i": i,
            "sent_range": [a, b - 1],
            "text": " ".join(sentences[a:b]),
            "compound_mean": sum(chunk) / len(chunk),
            "pct_pos": sum(c >= POS_THRESHOLD for c in chunk) / len(chunk),
            "pct_neg": sum(c <= NEG_THRESHOLD for c in chunk) / len(chunk),
        })
    overall = sum(scores) / len(scores) if scores else 0.0
    return sections, overall


def _round(obj, nd=4):
    if isinstance(obj, float):
        return round(obj, nd)
    if isinstance(obj, dict):
        return {k: _round(v, nd) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_round(v, nd) for v in obj]
    return obj


def analyze_text(text, n_sections=None, sia=None):
    """Full NLTK analysis of one text. Same function in the build and in the browser."""
    sentences = split_sentences(text)
    words = tokenize_words(sentences)
    stop = stopword_set()
    sections, overall = sentiment_by_section(sentences, n_sections, sia)
    result = {
        "stats": {"tokens": len(words), "types": len(set(words)), "sentences": len(sentences)},
        "richness": richness(words, len(sentences)),
        "top_words": top_words(words, stop),
        "collocations": collocations(words, stop),
        "sections": sections,
        "sentiment_overall": overall,
    }
    return _round(result)


def analyze_text_json(text):
    """Entry point for the Pyodide worker: JSON string in, JSON string out."""
    import nltk
    return json.dumps({"nltk_version": nltk.__version__, **analyze_text(text)})
