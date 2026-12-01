// Live tab: NLTK in the browser via Pyodide, in a module Web Worker. Loads only after the user clicks.
import { renderNltk } from "./render.js";
import { esc } from "./charts.js";

let worker = null, ready = null, wired = false;
const $ = s => document.querySelector(s);

function post(msg) {
  return new Promise((resolve, reject) => {
    const id = Math.random().toString(36).slice(2);
    const on = e => {
      if (e.data.id !== id) return;
      if (e.data.type === "status") { $("#live-status").textContent = e.data.text; return; }
      worker.removeEventListener("message", on);
      e.data.error ? reject(new Error(e.data.error)) : resolve(e.data);
    };
    worker.addEventListener("message", on);
    worker.postMessage({ id, ...msg });
  });
}

function ensureWorker() {
  if (!ready) {
    worker = new Worker(new URL("./worker.mjs", import.meta.url), { type: "module" }); // Pyodide needs a module worker
    worker.addEventListener("error", e => { $("#live-status").innerHTML = `<span class="err">The Python runtime could not start (${esc(e.message || "network or CDN blocked")}).</span>`; });
    ready = post({ type: "init" });
  }
  return ready;
}

export function init() {
  if (wired) return;
  wired = true;
  $("#analyze").addEventListener("click", async () => {
    const text = $("#user-text").value.trim();
    const btn = $("#analyze");
    if (text.split(/\s+/).length < 15) { $("#live-status").textContent = "Please enter at least 15 words."; return; }
    btn.disabled = true;
    try {
      const t0 = performance.now();
      await ensureWorker();
      $("#live-status").textContent = "Analyzing…";
      const { result } = await post({ type: "analyze", text });
      const d = JSON.parse(result);
      renderNltk($("#live-results"), d, { live: true });
      $("#live-status").textContent = `Done in ${((performance.now() - t0) / 1000).toFixed(1)} s with NLTK ${d.nltk_version} in your browser.`;
    } catch (e) {
      ready = null;
      $("#live-status").innerHTML = `<span class="err">Live analysis failed: ${esc(e.message)}</span>`;
    } finally { btn.disabled = false; }
  });
}
