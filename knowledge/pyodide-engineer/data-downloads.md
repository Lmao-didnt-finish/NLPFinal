# NLTK data downloads and locations

**Sources**
- https://www.nltk.org/data.html

## Key facts
- Interactive: `import nltk; nltk.download()`. Command line: `python -m nltk.downloader all`; central install `sudo python -m nltk.downloader -d /usr/local/share/nltk_data all`.
- `-d` chooses the download location; if used you must also set `NLTK_DATA` to that location.
- Manual install: create `nltk_data` with subfolders such as `corpora`, `taggers`, `tokenizers`, unzip packages into the matching subfolder, set `NLTK_DATA`.
- Proxy: `nltk.set_proxy('http://proxy:3128', ('USER','PASS'))` before `nltk.download()`.
- The page does NOT document the `nltk.data.path` search order.

## How we use it in this project
- Needed packages: `punkt_tab`, `stopwords`, `vader_lexicon`, `inaugural`. Download to `data/nltk_data` with `-d` and set `NLTK_DATA=data/nltk_data`.
- Copy the first three into the site for Pyodide.

**Verification:** Fetched from the official page(s) on 30 Nov 2026. Package names `punkt_tab` etc. are background knowledge.
