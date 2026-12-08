I'll dedupe the data, aggregate no-shows by clinic and insurance, then build the page.

`no_show_rate_by_clinic.html` is the complete page: a bar chart of no-show rate by clinic with an insurance dropdown, with no external dependencies. I rendered it in Chrome at desktop and mobile widths and checked the figures against the CSV.

- **Duplicates:** 5 exact duplicate rows removed, leaving 600 visits from the original 605.
- **Overall:** 12.2% no-show rate (73 of 600). Neurology is highest at 18.5% and Gastroenterology lowest at 8.4%.
- **Self-pay is thin:** only 5–14 visits per clinic, so those rates swing widely; the page shows a caution note when any bar rests on fewer than 20 visits.

Choices I made that you may want changed:

- **Embedded data:** the page holds the de-duplicated counts per clinic and insurance type, not the raw rows, so it won't pick up changes to the CSV.
- **Sort order:** bars re-sort highest-first for each filter.
- **Axis:** fixed at 0–40% so bar lengths stay comparable when you switch insurance types.

---
**The HTML file Claude produced (no_show_rate_by_clinic.html):**

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>No-show rate by clinic</title>
<style>
  :root {
    color-scheme: light;
    --page: #f9f9f7;
    --surface: #fcfcfb;
    --text-primary: #0b0b0b;
    --text-secondary: #52514e;
    --text-muted: #898781;
    --grid: #e1e0d9;
    --baseline: #c3c2b7;
    --border: rgba(11, 11, 11, 0.10);
    --series-1: #2a78d6;
    --hover-wash: rgba(11, 11, 11, 0.04);
    --label-w: 150px;
    --reserve: 132px;
  }
  @media (prefers-color-scheme: dark) {
    :root {
      color-scheme: dark;
      --page: #0d0d0d;
      --surface: #1a1a19;
      --text-primary: #f0efec;
      --text-secondary: #c3c2b7;
      --text-muted: #898781;
      --grid: #2c2c2a;
      --baseline: #383835;
      --border: rgba(255, 255, 255, 0.10);
      --series-1: #3987e5;
      --hover-wash: rgba(255, 255, 255, 0.05);
    }
  }

  * { box-sizing: border-box; }
  body {
    margin: 0;
    padding: 32px 16px 48px;
    background: var(--page);
    color: var(--text-primary);
    font: 14px/1.45 system-ui, -apple-system, "Segoe UI", sans-serif;
  }
  main { max-width: 760px; margin: 0 auto; }

  h1 { margin: 0 0 4px; font-size: 22px; font-weight: 600; letter-spacing: -0.01em; }
  .subtitle { margin: 0 0 20px; color: var(--text-secondary); }

  /* Filter row: sits above everything it scopes */
  .filters { display: flex; align-items: center; gap: 8px; margin-bottom: 12px; }
  .filters label { color: var(--text-secondary); font-size: 13px; }
  .filters select {
    font: inherit;
    color: var(--text-primary);
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 6px 28px 6px 10px;
    min-width: 190px;
  }
  .filters select:focus-visible,
  .row:focus-visible,
  summary:focus-visible { outline: 2px solid var(--series-1); outline-offset: 2px; }

  .card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 20px;
  }
  .summary { margin: 0 0 18px; color: var(--text-secondary); }
  .summary strong { color: var(--text-primary); font-weight: 600; }

  /* Chart */
  .plot { position: relative; }
  .gridlines {
    position: absolute;
    top: 0; bottom: 24px;
    left: var(--label-w); right: var(--reserve);
    pointer-events: none;
  }
  .gridlines span {
    position: absolute; top: 0; bottom: 0;
    width: 1px; background: var(--grid);
  }
  .gridlines span:first-child { background: var(--baseline); }

  .rows { position: relative; display: flex; flex-direction: column; }
  .row {
    display: grid;
    grid-template-columns: var(--label-w) 1fr;
    align-items: center;
    padding: 9px 0;
    border-radius: 4px;
    cursor: default;
  }
  .row:hover, .row:focus-visible { background: var(--hover-wash); }
  .row:hover .bar, .row:focus-visible .bar { filter: brightness(1.12); }
  .name { padding-right: 12px; color: var(--text-primary); }
  .track { position: relative; height: 20px; margin-right: var(--reserve); }
  .bar {
    position: absolute; left: 0; top: 0; bottom: 0;
    background: var(--series-1);
    border-radius: 0 4px 4px 0;   /* rounded data-end, square at the baseline */
    transition: width 320ms ease;
  }
  .value {
    position: absolute; top: 50%;
    transform: translate(8px, -50%);
    white-space: nowrap;
    font-variant-numeric: tabular-nums;
    transition: left 320ms ease;
  }
  .value b { font-weight: 600; }
  .value span { color: var(--text-muted); font-size: 13px; }

  .axis {
    position: relative; height: 24px;
    margin-left: var(--label-w); margin-right: var(--reserve);
  }
  .axis span {
    position: absolute; top: 6px;
    transform: translateX(-50%);
    color: var(--text-muted); font-size: 12px;
    font-variant-numeric: tabular-nums;
  }

  .note { margin: 14px 0 0; color: var(--text-secondary); font-size: 13px; }
  .note:empty { display: none; }

  /* Table view */
  details { margin-top: 16px; border-top: 1px solid var(--grid); padding-top: 12px; }
  summary { cursor: pointer; color: var(--text-secondary); font-size: 13px; width: fit-content; border-radius: 4px; }
  table { width: 100%; border-collapse: collapse; margin-top: 10px; font-variant-numeric: tabular-nums; }
  th, td { text-align: right; padding: 6px 8px; border-bottom: 1px solid var(--grid); }
  th:first-child, td:first-child { text-align: left; padding-left: 0; }
  th { color: var(--text-secondary); font-weight: 500; font-size: 13px; }
  tfoot td { font-weight: 600; border-bottom: 0; }

  .source { margin: 14px 2px 0; color: var(--text-muted); font-size: 12px; }

  /* Tooltip */
  .tooltip {
    position: fixed; z-index: 10; pointer-events: none;
    background: var(--surface); color: var(--text-primary);
    border: 1px solid var(--border); border-radius: 8px;
    padding: 8px 10px; font-size: 13px; line-height: 1.4;
    box-shadow: 0 4px 16px rgba(0, 0, 0, 0.14);
    opacity: 0; transition: opacity 100ms;
  }
  .tooltip.show { opacity: 1; }
  .tooltip .tt-value { font-size: 16px; font-weight: 600; }
  .tooltip .tt-key {
    display: inline-block; width: 12px; height: 3px; border-radius: 2px;
    background: var(--series-1); vertical-align: middle; margin-right: 6px;
  }
  .tooltip .tt-sub { color: var(--text-secondary); }

  @media (max-width: 560px) {
    :root { --label-w: 0px; --reserve: 124px; }
    .row { grid-template-columns: 1fr; row-gap: 4px; }
    .card { padding: 16px; }
    .filters select { flex: 1; }
  }
  @media (prefers-reduced-motion: reduce) {
    .bar, .value, .tooltip { transition: none; }
  }
</style>
</head>
<body>
<main>
  <h1>No-show rate by clinic</h1>
  <p class="subtitle">Share of scheduled visits where the patient did not attend, Jan – Dec 2025</p>

  <div class="filters">
    <label for="insurance">Insurance</label>
    <select id="insurance"></select>
  </div>

  <section class="card" aria-labelledby="summary">
    <p class="summary" id="summary" aria-live="polite"></p>

    <div class="plot" role="group" aria-label="Bar chart of no-show rate by clinic">
      <div class="gridlines" id="gridlines" aria-hidden="true"></div>
      <div class="rows" id="rows"></div>
      <div class="axis" id="axis" aria-hidden="true"></div>
    </div>

    <p class="note" id="note"></p>

    <details>
      <summary>View as table</summary>
      <table>
        <thead>
          <tr><th scope="col">Clinic</th><th scope="col">Visits</th><th scope="col">No-shows</th><th scope="col">No-show rate</th></tr>
        </thead>
        <tbody id="tbody"></tbody>
        <tfoot id="tfoot"></tfoot>
      </table>
    </details>
  </section>

  <p class="source">Source: clinic_visits.csv. 605 rows; 5 exact duplicate rows removed, leaving 600 visits.</p>
</main>

<div class="tooltip" id="tooltip" role="status"></div>

<script>
(function () {
  "use strict";

  // Visit and no-show counts per clinic x insurance, computed from
  // clinic_visits.csv AFTER removing exact duplicate rows (605 -> 600 rows).
  var DATA = [
    { clinic: "Cardiology",       insurance: "Commercial", visits: 48, noShows: 3 },
    { clinic: "Cardiology",       insurance: "Medicaid",   visits: 46, noShows: 10 },
    { clinic: "Cardiology",       insurance: "Self-pay",   visits: 5,  noShows: 0 },
    { clinic: "Endocrinology",    insurance: "Commercial", visits: 53, noShows: 2 },
    { clinic: "Endocrinology",    insurance: "Medicaid",   visits: 50, noShows: 8 },
    { clinic: "Endocrinology",    insurance: "Self-pay",   visits: 8,  noShows: 3 },
    { clinic: "Gastroenterology", insurance: "Commercial", visits: 58, noShows: 3 },
    { clinic: "Gastroenterology", insurance: "Medicaid",   visits: 55, noShows: 6 },
    { clinic: "Gastroenterology", insurance: "Self-pay",   visits: 6,  noShows: 1 },
    { clinic: "Neurology",        insurance: "Commercial", visits: 67, noShows: 11 },
    { clinic: "Neurology",        insurance: "Medicaid",   visits: 54, noShows: 12 },
    { clinic: "Neurology",        insurance: "Self-pay",   visits: 9,  noShows: 1 },
    { clinic: "Pulmonary",        insurance: "Commercial", visits: 75, noShows: 3 },
    { clinic: "Pulmonary",        insurance: "Medicaid",   visits: 52, noShows: 7 },
    { clinic: "Pulmonary",        insurance: "Self-pay",   visits: 14, noShows: 3 }
  ];

  var ALL = "All insurance types";
  var AXIS_MAX = 40;          // percent; fixed so bars stay comparable across filters
  var TICKS = [0, 10, 20, 30, 40];
  var SMALL_N = 20;

  function unique(key) {
    var seen = [];
    DATA.forEach(function (d) { if (seen.indexOf(d[key]) === -1) seen.push(d[key]); });
    return seen;
  }
  var clinics = unique("clinic");
  var insurances = unique("insurance");

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text !== undefined) n.textContent = text;
    return n;
  }
  function pct(noShows, visits) { return visits ? (100 * noShows / visits) : 0; }
  function fmt(p) { return p.toFixed(1) + "%"; }

  // ---- static scaffolding -------------------------------------------------
  var select = document.getElementById("insurance");
  [ALL].concat(insurances).forEach(function (name) {
    var o = el("option", "", name);
    o.value = name;
    select.appendChild(o);
  });

  var gridlines = document.getElementById("gridlines");
  var axis = document.getElementById("axis");
  TICKS.forEach(function (t) {
    var left = (100 * t / AXIS_MAX) + "%";
    var g = el("span"); g.style.left = left; gridlines.appendChild(g);
    var a = el("span", "", t + "%"); a.style.left = left; axis.appendChild(a);
  });

  var rowsEl = document.getElementById("rows");
  var rowByClinic = {};
  clinics.forEach(function (c) {
    var row = el("div", "row");
    row.tabIndex = 0;
    var name = el("div", "name", c);
    var track = el("div", "track");
    var bar = el("div", "bar");
    var value = el("div", "value");
    var strong = el("b");
    var detail = el("span");
    value.appendChild(strong); value.appendChild(detail);
    track.appendChild(bar); track.appendChild(value);
    row.appendChild(name); row.appendChild(track);
    rowsEl.appendChild(row);
    rowByClinic[c] = { row: row, bar: bar, value: value, strong: strong, detail: detail, stats: null };

    row.addEventListener("pointermove", function (e) { showTip(c, e.clientX, e.clientY); });
    row.addEventListener("pointerleave", hideTip);
    row.addEventListener("focus", function () {
      var r = track.getBoundingClientRect();
      showTip(c, r.left + 24, r.bottom);
    });
    row.addEventListener("blur", hideTip);
  });

  // ---- tooltip ------------------------------------------------------------
  var tip = document.getElementById("tooltip");
  function showTip(clinic, x, y) {
    var s = rowByClinic[clinic].stats;
    if (!s) return;
    tip.textContent = "";
    var head = el("div", "tt-value");
    head.appendChild(el("span", "tt-key"));
    head.appendChild(document.createTextNode(fmt(s.rate)));
    tip.appendChild(head);
    tip.appendChild(el("div", "", clinic));
    tip.appendChild(el("div", "tt-sub",
      s.noShows + (s.noShows === 1 ? " no-show" : " no-shows") + " of " + s.visits + " visits"));
    tip.appendChild(el("div", "tt-sub", select.value));
    tip.classList.add("show");
    var w = tip.offsetWidth, h = tip.offsetHeight;
    var left = Math.min(x + 14, window.innerWidth - w - 8);
    var top = y + 14;
    if (top + h > window.innerHeight - 8) top = y - h - 10;
    tip.style.left = Math.max(8, left) + "px";
    tip.style.top = Math.max(8, top) + "px";
  }
  function hideTip() { tip.classList.remove("show"); }

  // ---- render -------------------------------------------------------------
  function render() {
    var choice = select.value;
    var stats = clinics.map(function (c) {
      var visits = 0, noShows = 0;
      DATA.forEach(function (d) {
        if (d.clinic === c && (choice === ALL || d.insurance === choice)) {
          visits += d.visits; noShows += d.noShows;
        }
      });
      return { clinic: c, visits: visits, noShows: noShows, rate: pct(noShows, visits) };
    });

    // Highest rate first; ties alphabetical.
    var ordered = stats.slice().sort(function (a, b) {
      return b.rate - a.rate || a.clinic.localeCompare(b.clinic);
    });

    var totalVisits = 0, totalNoShows = 0;
    ordered.forEach(function (s, i) {
      totalVisits += s.visits; totalNoShows += s.noShows;
      var r = rowByClinic[s.clinic];
      var w = Math.min(100, 100 * s.rate / AXIS_MAX);
      r.stats = s;
      r.row.style.order = i;
      r.bar.style.width = w + "%";
      r.value.style.left = w + "%";
      r.strong.textContent = fmt(s.rate);
      r.detail.textContent = " · " + s.noShows + " of " + s.visits;
      r.row.setAttribute("aria-label",
        s.clinic + ": " + fmt(s.rate) + " no-show rate, " + s.noShows + " of " + s.visits + " visits");
    });

    // Summary
    var summary = document.getElementById("summary");
    summary.textContent = "";
    summary.appendChild(document.createTextNode(
      (choice === ALL ? "All insurance types" : choice) + ": "));
    summary.appendChild(el("strong", "", fmt(pct(totalNoShows, totalVisits))));
    summary.appendChild(document.createTextNode(
      " no-show rate overall (" + totalNoShows + " of " + totalVisits + " visits)"));

    // Small-sample caution
    var small = ordered.filter(function (s) { return s.visits < SMALL_N; });
    document.getElementById("note").textContent = small.length
      ? "Small samples: " + small.map(function (s) { return s.clinic + " (" + s.visits + " visits)"; }).join(", ") +
        ". Rates based on fewer than " + SMALL_N + " visits can swing widely."
      : "";

    // Table view
    var tbody = document.getElementById("tbody");
    tbody.textContent = "";
    ordered.forEach(function (s) {
      var tr = el("tr");
      var th = el("th", "", s.clinic); th.scope = "row";
      th.style.color = "inherit"; th.style.fontWeight = "400"; th.style.fontSize = "inherit";
      tr.appendChild(th);
      tr.appendChild(el("td", "", String(s.visits)));
      tr.appendChild(el("td", "", String(s.noShows)));
      tr.appendChild(el("td", "", fmt(s.rate)));
      tbody.appendChild(tr);
    });
    var tfoot = document.getElementById("tfoot");
    tfoot.textContent = "";
    var tr = el("tr");
    tr.appendChild(el("td", "", "All clinics"));
    tr.appendChild(el("td", "", String(totalVisits)));
    tr.appendChild(el("td", "", String(totalNoShows)));
    tr.appendChild(el("td", "", fmt(pct(totalNoShows, totalVisits))));
    tfoot.appendChild(tr);
  }

  select.addEventListener("change", render);
  render();
})();
</script>
</body>
</html>
```
