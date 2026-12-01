# Pyodide virtual file system

**Sources**
- https://pyodide.org/en/stable/usage/file-system.html

## Key facts
- Pyodide uses Emscripten's file system, exposed as `pyodide.FS`; the default is MEMFS (in memory).
- `pyodide.FS.writeFile('/hello.txt', data, {encoding: 'utf8'})`; `pyodide.FS.mkdirTree(dir)` creates a directory path.
- 'The data stored in MEMFS will be lost when the page is reloaded'; mount IDBFS to persist.
- The page does not mention a home directory.

## How we use it in this project
- Fetch NLTK data files from `/nltk_data/` and write them under the same tree in MEMFS, then `nltk.data.path.insert(0, '/nltk_data')`.

**Verification:** Fetched from the official page(s) on 30 Nov 2026.
