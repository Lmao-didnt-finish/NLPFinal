import { esc, barList, arcChart } from "./charts.js";

const pct = v => (v * 100).toFixed(1) + "%";
const f2 = v => v.toFixed(2);

export function metricCards(d) {
  const r = d.richness, s = d.stats;
  const cards = [
    ["Tokens", s.tokens.toLocaleString(), "Word tokens (letters only, lowercased)."],
    ["Types", s.types.toLocaleString(), "Distinct words."],
    ["MATTR", r.mattr.toFixed(3), `Moving-average type-token ratio (window ${r.mattr_window}). Best metric for comparing texts of different length.` + (r.mattr_is_plain_ttr ? " Text shorter than the window, so this is plain TTR." : "")],
    ["Root TTR", f2(r.root_ttr), "Types / sqrt(tokens). Less length-sensitive than TTR."],
    ["TTR", r.ttr.toFixed(3), "Types / tokens. Falls as texts get longer, so do not compare long and short texts with it."],
    ["Hapax ratio", pct(r.hapax_ratio), "Share of tokens that are words used exactly once."],
    ["Sentence length", f2(r.mean_sent_len), "Mean words per sentence."],
    ["Overall mood", (d.sentiment_overall ?? 0).toFixed(3), "Mean VADER compound over all sentences (-1 to 1)."],
  ];
  return '<div class="cards">' + cards.map(([l, v, dsc]) => `<div class="metric"><div class="v">${esc(v)}</div><div class="l">${esc(l)}</div><div class="d">${esc(dsc)}</div></div>`).join("") + "</div>";
}

function collocTable(rows) {
  if (!rows || !rows.length) return '<p class="note">No pair occurs twice or more after removing stopwords (the text is short).</p>';
  return '<div class="scroll"><table><thead><tr><th>Word pair</th><th>Count</th><th>Likelihood ratio</th></tr></thead><tbody>' +
    rows.map(c => `<tr><td>${esc(c.pair.join(" "))}</td><td>${c.count}</td><td>${c.score.toFixed(1)}</td></tr>`).join("") + "</tbody></table></div>";
}

// NLTK panels: richness, sentiment arc, top words, collocations. Works for build-time AND live (Pyodide) data.
export function renderNltk(root, d, { live = false } = {}) {
  root.innerHTML = `
    <section class="panel wide"><header><h2>Vocabulary richness</h2><span class="badge nltk">NLTK</span></header>
      <p class="note">${live ? "Computed live in your browser by NLTK running in Pyodide." : "Computed at build time with NLTK (FreqDist on NLTK tokens)."}</p>${metricCards(d)}</section>
    <section class="panel wide"><header><h2>Sentiment by section</h2><span class="badge nltk">NLTK · VADER</span></header>
      <p class="note">Each sentence is scored by VADER, then averaged per section. Click a point to read that section. VADER is tuned for modern social-media text, so formal or archaic language tends to score near neutral: treat this as a lexical signal, not a mood reading.</p>
      <div class="arc"></div><div class="section-text" aria-live="polite"></div></section>
    <section class="panel"><header><h2>Top words</h2><span class="badge nltk">NLTK · FreqDist</span></header>
      <p class="note">Stopwords (including archaic ones such as "shall" and "upon") removed.</p>${barList(d.top_words, "w", "nltk-fill")}</section>
    <section class="panel"><header><h2>Collocations</h2><span class="badge nltk">NLTK · bigrams</span></header>
      <p class="note">Word pairs that occur together more than chance, ranked by likelihood ratio.</p>${collocTable(d.collocations)}</section>`;
  const arc = root.querySelector(".arc"), txt = root.querySelector(".section-text");
  const select = i => {
    const s = d.sections[i];
    txt.innerHTML = `<strong>Section ${i + 1} of ${d.sections.length}</strong> · mean compound ${s.compound_mean.toFixed(3)} · ${Math.round(s.pct_pos * 100)}% positive, ${Math.round(s.pct_neg * 100)}% negative sentences<br>${esc(s.text)}`;
    arcChart(arc, d.sections, select, i);
    arc.querySelectorAll(".pt")[i]?.focus({ preventScroll: true });
  };
  arcChart(arc, d.sections, select, 0);
  const s0 = d.sections[0];
  txt.innerHTML = `<strong>Section 1 of ${d.sections.length}</strong> · mean compound ${s0.compound_mean.toFixed(3)}<br>${esc(s0.text)}`;
}

// spaCy panels (build time only).
export function renderSpacy(root, d) {
  const e = d.entities;
  const groups = { people: ["People", e.people], places: ["Places", e.places], orgs: ["Organisations", e.orgs], groups: ["Groups (nationalities etc.)", e.groups] };
  root.innerHTML = `
    <section class="panel"><header><h2>Named entities</h2><span class="badge spacy">spaCy · NER</span></header>
      <p class="note">en_core_web_sm plus a small EntityRuler. The model was trained on modern text, so expect mistakes on historical speeches.</p>
      <div class="tabs-in" role="group" aria-label="Entity type">${Object.entries(groups).map(([k, [l]], i) => `<button type="button" data-k="${k}" aria-pressed="${i === 0}">${esc(l)}</button>`).join("")}</div>
      <div class="ents"></div></section>
    <section class="panel"><header><h2>Noun phrases</h2><span class="badge spacy">spaCy · noun chunks</span></header>
      <p class="note">Base noun phrases, lemmatised and lowercased, without determiners.</p>${barList(d.noun_chunks.slice(0, 15), "text", "spacy-fill")}</section>
    <section class="panel wide"><header><h2>What does "we" do?</h2><span class="badge spacy">spaCy · dependency parse</span></header>
      <p class="note">Main verbs whose grammatical subject is "we" (for example "we pledge", "we shall resolve"), found with the dependency parse.</p>${barList(d.we_verbs, "lemma", "spacy-fill")}</section>`;
  const host = root.querySelector(".ents");
  const show = k => { host.innerHTML = barList(groups[k][1], "text", "spacy-fill"); root.querySelectorAll(".tabs-in button").forEach(b => b.setAttribute("aria-pressed", b.dataset.k === k)); };
  root.querySelectorAll(".tabs-in button").forEach(b => b.addEventListener("click", () => show(b.dataset.k)));
  show("people");
}
