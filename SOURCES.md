# Sources and licences

## Text
- **NLTK `inaugural` corpus** (C-Span Inaugural Address Corpus): U.S. presidential inaugural addresses, 1789 to 2009. Downloaded at build time by `scripts/fetch_corpus.py` via `nltk.download("inaugural")`. See https://www.nltk.org/howto/corpus.html.
- Licence reasoning (not legal advice): speeches first published in 1930 or earlier are in the U.S. public domain by age; later inaugural addresses are generally works of the U.S. federal government. A project-research page lists Project Gutenberg #925 (the same kind of text) as "Public domain in the USA": https://gutenberg.org/ebooks/925.
- TODO for the curator: run `inaugural.readme()` once and paste its provenance text here. It was not run in the authoring sandbox (no network).
- No modern copyrighted lyrics or speeches are included. A lyrics mode would use only pre-1931 hymns and folk songs.

## Software and data
- NLTK (Apache 2.0), VADER lexicon (Hutto & Gilbert, 2014), spaCy (MIT) and `en_core_web_sm` (see its model page for licence), Pyodide (MPL 2.0). Check each project's own licence page before redistribution.
- Pyodide runtime is loaded from the jsDelivr CDN at a pinned version (v314.0.8).

## Documentation used for the knowledge notes
See `knowledge/*/` (each note lists its sources and a `Verification:` line) and the Resources page of the site.
