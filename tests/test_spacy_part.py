import pytest
import spacy_part as s


def test_normalise_entity():
    assert s.normalise_entity("the Union") == "Union"
    assert s.normalise_entity("Lincoln's") == "Lincoln"
    assert s.normalise_entity("Fellow-Citizens") is None
    assert s.normalise_entity("A") is None


def test_pipeline_and_extraction():
    spacy = pytest.importorskip("spacy")
    try:
        nlp = s.load_nlp()
    except OSError:
        pytest.skip("en_core_web_sm not installed")
    out = s.analyze_text(nlp, "Abraham Lincoln spoke in Washington. We pledge our honor, and we resolve to act.")
    assert set(out) == {"entities", "noun_chunks", "we_verbs"}
    assert set(out["entities"]) == {"people", "places", "orgs", "groups"}
