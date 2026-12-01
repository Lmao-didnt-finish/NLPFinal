---
name: vendored-nltk-data
description: "Use when making NLTK data available offline for builds: download once, set NLTK_DATA, copy to the publish folder for Pyodide."
---

# vendored-nltk-data

**Primary:** pipeline-engineer  |  **Supporting:** nltk-expert, netlify-engineer

- Download: `python -m nltk.downloader -d data/nltk_data punkt_tab stopwords vader_lexicon inaugural`, then set `NLTK_DATA=data/nltk_data` (required when using `-d`).
- The build script runs the downloader if the data is missing (Netlify builds have network), so a fresh clone works.
- Copy the three small data packages into `site/nltk_data/` at build so Pyodide can fetch them as static assets.
- Never call `nltk.download()` in the browser.

**Read first:** `knowledge/nltk-expert/data-downloads.md` (the sourced note behind this skill; check its `Verification:` line).
