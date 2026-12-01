// Module Web Worker: runs the SAME nltk_part.py as the build, inside Pyodide.
// Pyodide version is pinned (no "latest").
import { loadPyodide } from "https://cdn.jsdelivr.net/pyodide/v314.0.8/full/pyodide.mjs";

let py = null;
const status = (id, text) => self.postMessage({ id, type: "status", text });

async function init(id) {
  status(id, "Loading the Python runtime (first visit only, a few MB)…");
  py = await loadPyodide();
  status(id, "Loading NLTK…");
  await py.loadPackage("nltk");
  status(id, "Fetching NLTK data (tokenizer, stopwords, VADER lexicon)…");
  const base = new URL("../nltk_data/", import.meta.url);
  const files = await (await fetch(new URL("files.json", base))).json();
  for (const rel of files) {
    const r = await fetch(new URL(rel, base));
    if (!r.ok) throw new Error(`missing data file ${rel} (HTTP ${r.status})`);
    const path = "/nltk_data/" + rel;
    py.FS.mkdirTree(path.slice(0, path.lastIndexOf("/")));
    py.FS.writeFile(path, new Uint8Array(await r.arrayBuffer()));
  }
  const src = await (await fetch(new URL("../py/nltk_part.py", import.meta.url))).text();
  py.FS.mkdirTree("/app");
  py.FS.writeFile("/app/nltk_part.py", src);
  py.runPython("import sys; sys.path.insert(0, '/app'); import nltk_part; nltk_part.set_data_path('/nltk_data')");
}

self.onmessage = async e => {
  const { id, type, text } = e.data;
  try {
    if (type === "init") { await init(id); self.postMessage({ id, type: "done" }); }
    else if (type === "analyze") {
      py.globals.set("USER_TEXT", text);
      const result = py.runPython("nltk_part.analyze_text_json(USER_TEXT)");
      self.postMessage({ id, type: "done", result });
    }
  } catch (err) { self.postMessage({ id, error: String(err && err.message || err) }); }
};
