"""Build step: run NLTK and spaCy over the corpus and write static JSON for the site.

    python scripts/analyze.py

Writes (all under site/): data/<id>.json, data/index.json, data/build_info.json,
py/nltk_part.py (the SAME file the browser runs), nltk_data/... (self-hosted for Pyodide).
Set SKIP_ANALYSIS=1 to skip (use committed JSON as a fallback).
"""
import json
import os
import shutil
import sys
import time
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

SITE = ROOT / "site"


def write_json(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    # Deterministic: sorted keys, no timestamps.
    path.write_text(json.dumps(obj, indent=1, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")


def export_browser_assets(data_dir):
    """Copy nltk_part.py and the three small NLTK data packages next to the site for Pyodide."""
    (SITE / "py").mkdir(parents=True, exist_ok=True)
    shutil.copy(HERE / "nltk_part.py", SITE / "py" / "nltk_part.py")
    out = SITE / "nltk_data"
    if out.exists():
        shutil.rmtree(out)
    files = []

    def copy_tree(src, rel):
        for p in sorted(src.rglob("*")):
            if p.is_file():
                r = Path(rel) / p.relative_to(src)
                (out / r).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(p, out / r)
                files.append(str(r).replace(os.sep, "/"))

    punkt = data_dir / "tokenizers" / "punkt_tab" / "english"
    if not punkt.exists():
        z = data_dir / "tokenizers" / "punkt_tab.zip"
        if z.exists():
            zipfile.ZipFile(z).extractall(data_dir / "tokenizers")
    copy_tree(punkt, "tokenizers/punkt_tab/english")
    sw = data_dir / "corpora" / "stopwords" / "english"
    if not sw.exists():
        z = data_dir / "corpora" / "stopwords.zip"
        if z.exists():
            zipfile.ZipFile(z).extractall(data_dir / "corpora")
    (out / "corpora/stopwords").mkdir(parents=True, exist_ok=True)
    shutil.copy(sw, out / "corpora/stopwords/english")
    files.append("corpora/stopwords/english")
    lex_dir = out / "sentiment/vader_lexicon"
    lex_dir.mkdir(parents=True, exist_ok=True)
    lex_txt = data_dir / "sentiment" / "vader_lexicon" / "vader_lexicon.txt"
    if lex_txt.exists():
        shutil.copy(lex_txt, lex_dir / "vader_lexicon.txt")
    else:
        with zipfile.ZipFile(data_dir / "sentiment" / "vader_lexicon.zip") as z:
            (lex_dir / "vader_lexicon.txt").write_bytes(z.read("vader_lexicon/vader_lexicon.txt"))
    files.append("sentiment/vader_lexicon/vader_lexicon.txt")
    write_json(out / "files.json", sorted(files))


def main():
    if os.environ.get("SKIP_ANALYSIS") == "1":
        print("SKIP_ANALYSIS=1: using committed site/data")
        return
    t0 = time.perf_counter()
    import fetch_corpus
    import nltk_part
    import spacy_part
    import jsonschema
    import nltk

    data_dir = fetch_corpus.ensure_nltk_data()
    nltk_part.set_data_path(str(data_dir))
    entries = fetch_corpus.build_corpus()
    t1 = time.perf_counter()
    nlp = spacy_part.load_nlp()
    schema = json.loads((ROOT / "schema" / "text.schema.json").read_text(encoding="utf-8"))
    sia = nltk_part.make_sia()
    index = []
    for e in entries:
        text = (ROOT / "data" / "raw" / f"{e['id']}.txt").read_text(encoding="utf-8")
        result = {"id": e["id"],
                  "meta": {k: e[k] for k in ("title", "speaker", "year", "source_url", "license_note")}}
        result.update(nltk_part.analyze_text(text, sia=sia))
        result.update(spacy_part.analyze_text(nlp, text))
        result["sources"] = {"nltk": "tokens, stopwords, FreqDist, collocations, richness, VADER",
                             "spacy": "entities, noun chunks, lemmas, dependency parse"}
        jsonschema.validate(result, schema)
        write_json(SITE / "data" / f"{e['id']}.json", result)
        index.append({"id": e["id"], "title": e["title"], "speaker": e["speaker"], "year": e["year"],
                      "tokens": result["stats"]["tokens"], "mattr": result["richness"]["mattr"],
                      "sentiment_overall": result["sentiment_overall"],
                      "top_person": (result["entities"]["people"] or [{"text": ""}])[0]["text"]})
    t2 = time.perf_counter()
    write_json(SITE / "data" / "index.json", index)
    write_json(SITE / "data" / "build_info.json", {
        "texts": len(index), "nltk": nltk.__version__, **spacy_part.versions(nlp)})
    export_browser_assets(data_dir)
    print(f"analyzed {len(index)} texts | data prep {t1 - t0:.1f}s | analysis {t2 - t1:.1f}s | total {time.perf_counter() - t0:.1f}s")


if __name__ == "__main__":
    main()
