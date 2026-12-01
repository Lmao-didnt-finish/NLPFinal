"""spaCy half of the Speech & Lyrics Analyzer (build time only; spaCy is not available in Pyodide).

Outputs: people, places, groups and organisations (entities), noun phrases (lemma-based),
and "we + verb" dependency insights. Never computes NLTK metrics.
"""
import json
import re
from collections import Counter
from pathlib import Path

MODEL = "en_core_web_sm"
REQUIRED_COMPONENTS = {"tagger", "parser", "ner", "lemmatizer"}
PATTERNS_FILE = Path(__file__).resolve().parent.parent / "data" / "entity_patterns.jsonl"
TOP_ENTITIES = 15
TOP_CHUNKS = 30
TOP_WE_VERBS = 15

PLACE_LABELS = {"GPE", "LOC", "FAC"}
# Known false positives in oratory (title forms of address, deity references). Documented limitation.
BLOCKLIST = {"fellow-citizens", "fellow citizens", "fellow", "citizens", "god", "providence",
             "almighty", "amen", "heaven", "senate", "house"}


def load_nlp(patterns_file=PATTERNS_FILE):
    import spacy
    nlp = spacy.load(MODEL)
    missing = REQUIRED_COMPONENTS - set(nlp.pipe_names)
    if missing:
        raise RuntimeError(f"{MODEL} is missing components {sorted(missing)}; pipeline is {nlp.pipe_names}")
    patterns_file = Path(patterns_file)
    if patterns_file.exists():
        # Add BEFORE ner so the statistical NER respects the ruler's matches.
        ruler = nlp.add_pipe("entity_ruler", before="ner", config={"overwrite_ents": True})
        patterns = [json.loads(l) for l in patterns_file.read_text(encoding="utf-8").splitlines() if l.strip()]
        ruler.add_patterns(patterns)
    return nlp


def normalise_entity(text):
    t = " ".join(text.split()).strip(" \t\n\r.,;:!?\"()[]")
    t = re.sub(r"^(the|The|THE)\s+", "", t)
    t = re.sub(r"(’s|'s)$", "", t)
    t = t.strip()
    if len(t) < 2 or t.lower() in BLOCKLIST:
        return None
    return t


def _ranked(counter, key="text", k=TOP_ENTITIES):
    rows = sorted(counter.items(), key=lambda kv: (-kv[1], kv[0]))[:k]
    return [{key: t, "n": n} for t, n in rows]


def extract_entities(doc):
    buckets = {"people": Counter(), "places": Counter(), "orgs": Counter(), "groups": Counter()}
    for ent in doc.ents:
        text = normalise_entity(ent.text)
        if not text:
            continue
        if ent.label_ == "PERSON":
            buckets["people"][text] += 1
        elif ent.label_ in PLACE_LABELS:
            buckets["places"][text] += 1
        elif ent.label_ == "ORG":
            buckets["orgs"][text] += 1
        elif ent.label_ == "NORP":
            buckets["groups"][text] += 1
    return {name: _ranked(c) for name, c in buckets.items()}


def extract_noun_chunks(doc):
    counts = Counter()
    for chunk in doc.noun_chunks:
        if chunk.root.pos_ == "PRON":
            continue
        toks = [t for t in chunk if t.pos_ not in {"DET", "PRON", "PUNCT", "SPACE"}]
        if not toks:
            continue
        phrase = " ".join(t.lemma_.lower() for t in toks).strip()
        if len(phrase) < 3 or (len(toks) == 1 and toks[0].is_stop):
            continue
        counts[phrase] += 1
    return _ranked(counts, k=TOP_CHUNKS)


def extract_we_verbs(doc):
    """Main verbs whose grammatical subject is 'we' ('we pledge', 'we shall resolve')."""
    counts = Counter()
    for tok in doc:
        if tok.dep_ == "nsubj" and tok.lower_ == "we" and tok.head.pos_ == "VERB":
            counts[tok.head.lemma_.lower()] += 1
    return _ranked(counts, key="lemma", k=TOP_WE_VERBS)


def analyze_text(nlp, text):
    doc = nlp(" ".join(text.split()))
    return {"entities": extract_entities(doc), "noun_chunks": extract_noun_chunks(doc),
            "we_verbs": extract_we_verbs(doc)}


def versions(nlp):
    import spacy
    return {"spacy": spacy.__version__, "model": MODEL, "model_version": nlp.meta.get("version"),
            "pipeline": list(nlp.pipe_names)}
