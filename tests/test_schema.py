import json
from pathlib import Path
import jsonschema

SCHEMA = json.loads((Path(__file__).resolve().parent.parent / "schema" / "text.schema.json").read_text())

GOOD = {
    "id": "1861-lincoln",
    "meta": {"title": "t", "speaker": "Lincoln", "year": 1861, "source_url": "u"},
    "stats": {"tokens": 10, "types": 8, "sentences": 2},
    "richness": {"ttr": 0.8, "root_ttr": 2.5, "mattr": 0.8, "hapax_ratio": 0.6, "mean_sent_len": 5},
    "top_words": [{"w": "nation", "n": 3}],
    "collocations": [{"pair": ["civil", "war"], "score": 1.2, "count": 2}],
    "sections": [{"i": 0, "sent_range": [0, 1], "text": "x", "compound_mean": 0.1, "pct_pos": 0.5, "pct_neg": 0.0}],
    "entities": {"people": [], "places": [{"text": "Union", "n": 2}], "orgs": [], "groups": []},
    "noun_chunks": [{"text": "great nation", "n": 2}],
    "we_verbs": [{"lemma": "pledge", "n": 1}],
    "sources": {"nltk": "a", "spacy": "b"},
}


def test_good_example_validates():
    jsonschema.validate(GOOD, SCHEMA)


def test_bad_example_fails():
    bad = json.loads(json.dumps(GOOD))
    bad["sections"][0]["compound_mean"] = 3
    try:
        jsonschema.validate(bad, SCHEMA)
    except jsonschema.ValidationError:
        return
    raise AssertionError("schema accepted compound_mean=3")
