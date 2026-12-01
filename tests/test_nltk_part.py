"""Tests that need real NLTK + its data (skipped with a reason if missing)."""
import pytest

nltk = pytest.importorskip("nltk")
import nltk_part as n

TEXT = ("We love our country. We will never fail the nation. This is bad and terrible. "
        "We shall build a great and good future together. The nation will rise. Hope is not lost.")


@pytest.fixture(scope="module")
def result():
    try:
        return n.analyze_text(TEXT, n_sections=2)
    except LookupError as e:
        pytest.skip(f"NLTK data missing (run scripts/fetch_corpus.py): {e}")


def test_counts(result):
    s = result["stats"]
    assert s["sentences"] == 6 and s["tokens"] >= 30 and s["types"] <= s["tokens"]


def test_richness_ranges(result):
    r = result["richness"]
    assert 0 < r["ttr"] <= 1 and 0 < r["mattr"] <= 1 and 0 <= r["hapax_ratio"] <= 1
    assert r["mattr_is_plain_ttr"] is True


def test_sections_and_sentiment(result):
    secs = result["sections"]
    assert len(secs) == 2 and secs[0]["sent_range"][0] == 0
    assert all(-1 <= s["compound_mean"] <= 1 for s in secs)


def test_top_words_exclude_stopwords(result):
    words = {w["w"] for w in result["top_words"]}
    assert "the" not in words and "nation" in words


def test_deterministic():
    try:
        assert n.analyze_text(TEXT) == n.analyze_text(TEXT)
    except LookupError as e:
        pytest.skip(str(e))
