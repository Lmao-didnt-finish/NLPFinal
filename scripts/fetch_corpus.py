"""Prepare NLTK data and the speech corpus at build time (Netlify builds have network access).

- Downloads punkt_tab, stopwords, vader_lexicon, inaugural into NLTK_DATA (default data/nltk_data).
- Writes data/raw/<id>.txt and data/manifest.json from NLTK's `inaugural` corpus
  (the C-Span Inaugural Address Corpus).
"""
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NLTK_PACKAGES = ["punkt_tab", "stopwords", "vader_lexicon", "inaugural"]
LICENSE_NOTE = ("Text from NLTK's `inaugural` corpus (C-Span Inaugural Address Corpus). Speeches delivered by "
                "U.S. presidents; those published in 1930 or earlier are public domain by age, later ones are "
                "generally works of the U.S. federal government. Not legal advice; see SOURCES.md.")


def nltk_data_dir():
    d = Path(os.environ.get("NLTK_DATA") or ROOT / "data" / "nltk_data")
    if not d.is_absolute():
        d = ROOT / d
    return d


def ensure_nltk_data():
    import nltk
    d = nltk_data_dir()
    d.mkdir(parents=True, exist_ok=True)
    if str(d) not in nltk.data.path:
        nltk.data.path.insert(0, str(d))
    for pkg in NLTK_PACKAGES:
        ok = nltk.download(pkg, download_dir=str(d), quiet=True)
        if not ok:
            sys.exit(f"ERROR: could not download NLTK data package '{pkg}' into {d}. "
                     "Check network access, or vendor the data into data/nltk_data.")
    return d


def build_corpus(raw_dir=ROOT / "data" / "raw", manifest_path=ROOT / "data" / "manifest.json"):
    from nltk.corpus import inaugural
    raw_dir = Path(raw_dir)
    raw_dir.mkdir(parents=True, exist_ok=True)
    entries = []
    for fid in sorted(inaugural.fileids()):
        m = re.match(r"(\d{4})-(.+)\.txt$", fid)
        if not m:
            continue
        year, name = int(m.group(1)), m.group(2)
        tid = f"{year}-{name.lower()}"
        text = inaugural.raw(fid).strip()
        (raw_dir / f"{tid}.txt").write_text(text + "\n", encoding="utf-8")
        entries.append({"id": tid, "title": f"{year} inaugural address ({name})", "speaker": name,
                        "year": year, "source": "NLTK inaugural corpus",
                        "source_url": "https://www.nltk.org/howto/corpus.html", "license_note": LICENSE_NOTE})
    Path(manifest_path).write_text(json.dumps(entries, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return entries


if __name__ == "__main__":
    ensure_nltk_data()
    print(f"{len(build_corpus())} speeches written")
