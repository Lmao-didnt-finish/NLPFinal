// Hand-drawn SVG charts (no dependency).
export const esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

export function barList(rows, labelKey, cls) {
  if (!rows || !rows.length) return '<p class="note">Nothing found.</p>';
  const max = Math.max(...rows.map(r => r.n));
  return '<ul class="bars">' + rows.map(r =>
    `<li><span class="t" title="${esc(r[labelKey])}">${esc(r[labelKey])}</span><span class="b"><i class="${cls}" style="width:${Math.max(4, (r.n / max) * 100)}%"></i></span><span class="n">${r.n}</span></li>`
  ).join("") + "</ul>";
}

// Sentiment arc: x = section, y = mean VADER compound (-1..1). Click / Enter selects a section.
export function arcChart(host, sections, onSelect, selected = 0) {
  const W = 640, H = 260, L = 44, R = 16, T = 14, B = 34;
  const n = sections.length, x = i => L + (n === 1 ? (W - L - R) / 2 : (i / (n - 1)) * (W - L - R));
  const y = v => T + ((1 - v) / 2) * (H - T - B);
  const path = sections.map((s, i) => `${i ? "L" : "M"}${x(i).toFixed(1)},${y(s.compound_mean).toFixed(1)}`).join(" ");
  const grid = [-1, -0.5, 0, 0.5, 1].map(v => `<line class="axis" x1="${L}" x2="${W - R}" y1="${y(v)}" y2="${y(v)}" ${v === 0 ? 'stroke-width="2"' : 'stroke-dasharray="3 4"'}/><text x="${L - 6}" y="${y(v) + 4}" text-anchor="end">${v}</text>`).join("");
  const ticks = sections.map((s, i) => `<text x="${x(i)}" y="${H - 14}" text-anchor="middle">${i + 1}</text>`).join("");
  const pts = sections.map((s, i) => `<circle class="pt" tabindex="0" role="button" data-i="${i}" cx="${x(i)}" cy="${y(s.compound_mean)}" r="${i === selected ? 8 : 5.5}" fill="${i === selected ? "var(--accent)" : "var(--nltk)"}" stroke="var(--card)" stroke-width="2"><title>Section ${i + 1}: mean compound ${s.compound_mean.toFixed(3)} (${Math.round(s.pct_pos * 100)}% positive, ${Math.round(s.pct_neg * 100)}% negative sentences)</title></circle>`).join("");
  const summary = `Sentiment by section. ${sections.map((s, i) => `Section ${i + 1}: ${s.compound_mean.toFixed(2)}`).join("; ")}.`;
  host.innerHTML = `<svg class="chart" viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(summary)}">${grid}${ticks}<text x="${W / 2}" y="${H - 1}" text-anchor="middle">section (start to end of text)</text><path d="${path}" fill="none" stroke="var(--nltk)" stroke-width="2.5"/>${pts}</svg>`;
  const pick = i => onSelect(i);
  host.querySelectorAll(".pt").forEach(c => {
    c.addEventListener("click", () => pick(+c.dataset.i));
    c.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); pick(+c.dataset.i); } });
  });
}

// Scatter of all texts: x = year, y = chosen metric. Click selects a text.
export function scatter(host, rows, yKey, yLabel, selectedId, onSelect) {
  const W = 640, H = 280, L = 52, R = 16, T = 14, B = 38;
  const xs = rows.map(r => r.year), ys = rows.map(r => r[yKey]);
  const x0 = Math.min(...xs), x1 = Math.max(...xs);
  let y0 = Math.min(...ys), y1 = Math.max(...ys); const pad = (y1 - y0) * 0.08 || 0.05; y0 -= pad; y1 += pad;
  const X = v => L + ((v - x0) / (x1 - x0 || 1)) * (W - L - R), Y = v => T + (1 - (v - y0) / (y1 - y0 || 1)) * (H - T - B);
  const yt = [0, 0.25, 0.5, 0.75, 1].map(f => y0 + f * (y1 - y0));
  const xt = []; for (let yr = Math.ceil(x0 / 50) * 50; yr <= x1; yr += 50) xt.push(yr);
  const g = yt.map(v => `<line class="axis" x1="${L}" x2="${W - R}" y1="${Y(v)}" y2="${Y(v)}" stroke-dasharray="3 4"/><text x="${L - 6}" y="${Y(v) + 4}" text-anchor="end">${v.toFixed(2)}</text>`).join("") + xt.map(v => `<text x="${X(v)}" y="${H - 18}" text-anchor="middle">${v}</text>`).join("");
  const pts = rows.map(r => `<circle class="pt" tabindex="0" role="button" data-id="${esc(r.id)}" cx="${X(r.year)}" cy="${Y(r[yKey])}" r="${r.id === selectedId ? 8 : 5}" fill="${r.id === selectedId ? "var(--accent)" : "var(--nltk)"}" fill-opacity=".85" stroke="var(--card)" stroke-width="1.5"><title>${esc(r.title)}: ${r[yKey].toFixed(3)}</title></circle>`).join("");
  host.innerHTML = `<svg class="chart" viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(yLabel)} by year for ${rows.length} texts">${g}<text x="${W / 2}" y="${H - 2}" text-anchor="middle">year</text><text transform="translate(12 ${H / 2}) rotate(-90)" text-anchor="middle">${esc(yLabel)}</text>${pts}</svg>`;
  host.querySelectorAll(".pt").forEach(c => {
    c.addEventListener("click", () => onSelect(c.dataset.id));
    c.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); onSelect(c.dataset.id); } });
  });
}
