# spaCy displaCy visualizer

**Sources**
- https://spacy.io/usage/visualizers

## Key facts
- `displacy.serve(doc_or_docs)` starts a local server; `displacy.render(...)` returns markup as a string; `manual=True` takes pre-formatted data; `page=True` wraps in a full HTML page; `minify=True` compacts markup.
- Styles: `'dep'` (POS + dependencies), `'ent'` (named entities), `'span'` (overlapping spans). SVG export works for dependency parses, one Doc at a time.
- `ent` options: `ents` (types to show; None = all), `colors` (override). `dep` options: `compact` (default False), `distance`, `color`, `bg`, `font`, `offset_x` (default 50).
- The page's code blocks were empty in extraction; examples elsewhere are background knowledge.

## How we use it in this project
- At build time, `displacy.render(doc, style='ent', page=False)` can pre-render highlighted HTML for a sample passage into static JSON (stretch goal).

**Verification:** Mixed. Fetched on 30 Nov 2026: functions, styles and options. Background (unverified): any code example.
