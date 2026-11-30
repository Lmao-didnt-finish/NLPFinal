# 02 · spaCy: what it does best for this app

**Role in the app:** people, places, and noun phrases (plus lemmas and dependency-based insights).
**Status of snippets:** illustrative and **unverified**.

## 1. Version and install facts (checked Nov 30, 2026)

- spaCy is on the **3.8.x** line. PyPI metadata shows Python `>=3.10,<3.16`.
- **Release 3.8.20 (Nov 21, 2026) was marked yanked on PyPI. Pin a non-yanked version** (3.8.18 appeared in the release list; re-check before pinning).
- Install a model as a pip dependency, not via a runtime download:
  `en_core_web_sm @ https://github.com/explosion/spacy-models/releases/download/en_core_web_sm-3.8.0/en_core_web_sm-3.8.0-py3-none-any.whl`
  (URL pattern from background knowledge. Verify it resolves.)
- Model choice: **`en_core_web_sm`** (small, fast build) is the default. `en_core_web_md` is an optional accuracy bump. Avoid `_trf`: it needs PyTorch and is far too heavy for a build step.

## 2. What spaCy does best (mapped to the app)

| Feature | API | Use in app |
|---|---|---|
| Named entities | `doc.ents`, `ent.label_` | **PERSON** → people; **GPE / LOC / FAC** → places; also `ORG`, `NORP` (nationalities or groups), `DATE`. |
| Noun chunks | `doc.noun_chunks` | Top noun phrases (rank by frequency of lemmatized, lowercased chunk, minus pure-pronoun chunks). |
| Lemmas | `token.lemma_` | Normalize before counting ("nations/nation"). Needs the model's tagger + lemmatizer. |
| POS tags | `token.pos_` | Filter to NOUN/PROPN/VERB/ADJ for cleaner frequency lists. |
| Dependency parse | `token.dep_`, `token.head` | Rhetoric insights, e.g. verbs whose `nsubj` is "we" or "I" ("what we pledge/will/must"). |
| Sentence boundaries | `doc.sents` | Also available, but keep **NLTK** as the sentence splitter for sentiment so the NLTK/spaCy division stays clean. |

Pipeline in `en_core_web_sm`: `tok2vec, tagger, parser, attribute_ruler, lemmatizer, ner`. Disable nothing: NER and the parser are both needed.

```python
# Illustrative only (unverified)
import spacy
nlp = spacy.load("en_core_web_sm")
doc = nlp(text)
people = [e.text for e in doc.ents if e.label_ == "PERSON"]
places = [e.text for e in doc.ents if e.label_ in {"GPE", "LOC", "FAC"}]
chunks = [c.lemma_.lower() for c in doc.noun_chunks if c.root.pos_ != "PRON"]
we_verbs = [t.head.lemma_ for t in doc if t.dep_ == "nsubj" and t.lower_ == "we"]
```

## 3. Known pitfalls with historical speeches

- The English models are trained on modern text (OntoNotes-style news and web). Expect **errors on archaic text**: "Providence" or "Almighty" tagged oddly, titles like "Fellow-Citizens" mis-chunked, mis-labelled `GPE` vs `NORP` ("the Union", "Americans").
- **Handle this explicitly:** (a) normalise entity text (strip leading "the", trailing possessive `'s`); (b) add a small `EntityRuler` or blocklist for known false positives; (c) keep a short "model limitations" section in the report. It is good rubric material.
- Long inputs: spaCy's default `nlp.max_length` is 1,000,000 characters. Speeches are far below that. Process per section if you want per-section entities.
- `doc.noun_chunks` depends on the parser. If you disable the parser, it raises an error.

## 4. Size and runtime budget (why it's a build-time job)

- spaCy has compiled (Cython) dependencies and a statistical model, so the whole stack is heavy. Running it on the Netlify **build** machine is fine. Running it in a Netlify Function is not possible (no Python runtime) and running it in Pyodide is not supported out of the box (see `04-netlify-capabilities.md`).
- Estimated build cost for ~60 short texts with `sm`: seconds to a minute or so. Measure it.

## 5. Division of labour with NLTK (keep it clean)

| NLTK owns | spaCy owns |
|---|---|
| sentence + word tokenization for stats | entities |
| stopwords, FreqDist, collocations | noun chunks |
| VADER sentiment per section | lemmas, POS, dependency insights |
| vocabulary richness metrics | |

One text goes through **both** in the same Python pipeline (`analyze.py`). Both libraries' outputs merge into one JSON per text.

## Sources
- spaCy on PyPI: https://pypi.org/project/spacy
- Version/yank info: https://simple-repository.app.cern.ch/project/spacy (3.8.20 yanked, released Nov 21, 2026)
- spaCy-in-browser status: https://github.com/pyodide/pyodide/issues/731 (community attempts only)
- Everything else: background knowledge of the spaCy API. Re-verify at https://spacy.io/models/en.
