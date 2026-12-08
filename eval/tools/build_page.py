#!/usr/bin/env python3
"""Builds eval/task-bank.html (the shareable page) and eval/files/pilot-task-files.zip from tasks.json.
Run: python3 -I eval/tools/build_page.py
"""
import json, os, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = os.path.join(ROOT, 'files')
data = json.load(open(os.path.join(ROOT, 'tasks.json')))

# every test file plus the score sheet, in one zip
ZIP = 'pilot-task-files.zip'
with zipfile.ZipFile(os.path.join(FILES, ZIP), 'w', zipfile.ZIP_DEFLATED) as z:
    for f in data['files']:
        z.write(os.path.join(FILES, f['name']), 'pilot-task-files/' + f['name'])
    z.write(os.path.join(FILES, 'score_sheet.csv'), 'pilot-task-files/score_sheet.csv')
data['zip'] = {'name': ZIP, 'bytes': os.path.getsize(os.path.join(FILES, ZIP))}
data['sheet'] = {'name': 'score_sheet.csv', 'bytes': os.path.getsize(os.path.join(FILES, 'score_sheet.csv'))}
# code files cannot be offered as downloads (.py/.sql are not allowed), so the page copies them instead
data['code'] = {n: open(os.path.join(FILES, n), encoding='utf-8').read() for n in ('buggy_dosing.py', 'slow_query.sql')}

PAGE = r'''<title>Pilot Task Bank</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Poppins:wght@500;600&family=Plus+Jakarta+Sans:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap">
<style>
/* Layout: one centered column of self-contained task cards under a sticky filter bar; on wide screens each card puts the prompt beside its scoring guide. */
:root {
  --bg: #f2f5f8; --surface: #ffffff; --well: #edf1f5; --ink: #13202d; --muted: #586776;
  --accent: #0a6c88; --accent-ink: #ffffff; --accent-soft: #dbecf2;
  --flag: #b3261e; --flag-soft: #fbeae8; --good: #1e7a4c;
  --shadow: 0 1px 2px rgba(19,32,45,.05), 0 6px 18px rgba(19,32,45,.06);
  --font-display: "Poppins", "Avenir Next", "Segoe UI", sans-serif;
  --font-body: "Plus Jakarta Sans", "Segoe UI", system-ui, sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, "SF Mono", Menlo, Consolas, monospace;
  --r-card: 16px; --r-inner: 11px;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    --bg: #0d1319; --surface: #141c25; --well: #1b2530; --ink: #e4ebf1; --muted: #93a2b1;
    --accent: #5fc3dd; --accent-ink: #052430; --accent-soft: #11313d;
    --flag: #f2918a; --flag-soft: #3a1d1b; --good: #6fd3a0;
    --shadow: 0 1px 2px rgba(0,0,0,.35), 0 8px 22px rgba(0,0,0,.3);
    color-scheme: dark;
  }
}
:root[data-theme="dark"] {
  --bg: #0d1319; --surface: #141c25; --well: #1b2530; --ink: #e4ebf1; --muted: #93a2b1;
  --accent: #5fc3dd; --accent-ink: #052430; --accent-soft: #11313d;
  --flag: #f2918a; --flag-soft: #3a1d1b; --good: #6fd3a0;
  --shadow: 0 1px 2px rgba(0,0,0,.35), 0 8px 22px rgba(0,0,0,.3);
  color-scheme: dark;
}
* { box-sizing: border-box; }
body { background: var(--bg); color: var(--ink); font: 15px/1.6 var(--font-body); -webkit-font-smoothing: antialiased; }
body::before { content: ""; position: fixed; inset: 0 0 auto; height: env(safe-area-inset-top, 0px); z-index: 10; background: var(--bg); }
.wrap { max-width: 1120px; margin: 0 auto; padding-block: 28px 72px;
  padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px));
  display: grid; gap: 22px; }
h2, h3 { font-family: var(--font-display); font-weight: 600; text-wrap: balance; margin: 0; letter-spacing: -0.01em; }
h2 { font-size: 20px; }
h3 { font-size: 17px; line-height: 1.35; }
.label { font-size: 12px; font-weight: 600; letter-spacing: .06em; text-transform: uppercase; color: var(--muted); }
button { font: inherit; color: inherit; cursor: pointer; }
:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; border-radius: 8px; }
.ico { width: 18px; height: 18px; flex: none; stroke: currentColor; fill: none; stroke-width: 1.8; stroke-linecap: round; stroke-linejoin: round; }

/* run card */
.run { background: var(--surface); border-radius: var(--r-card); box-shadow: var(--shadow); padding: 22px 24px;
  display: grid; grid-template-columns: minmax(0, 1.6fr) minmax(0, 1fr); gap: 26px; }
.run ol { margin: 12px 0 0; padding: 0; list-style: none; counter-reset: step; display: grid; gap: 9px; }
.run li { counter-increment: step; display: grid; grid-template-columns: 26px minmax(0, 1fr); gap: 10px; align-items: start; }
.run li::before { content: counter(step); font: 600 12px/26px var(--font-display); text-align: center; width: 26px; height: 26px;
  border-radius: 50%; background: var(--accent-soft); color: var(--accent); }
.packs { display: grid; gap: 12px; align-content: start; }
.pack { display: flex; align-items: center; gap: 12px; width: 100%; text-align: left; border: 0; border-radius: var(--r-inner);
  background: var(--well); padding: 14px 16px; }
.pack.primary { background: var(--accent); color: var(--accent-ink); }
.pack .t { font-weight: 600; display: block; }
.pack .s { font-size: 13px; opacity: .8; display: block; }
.pack:hover { filter: brightness(1.04); }
.stats { display: flex; flex-wrap: wrap; gap: 18px; margin-top: 4px; }
.stat b { font: 600 22px/1 var(--font-display); display: block; font-variant-numeric: tabular-nums; }
.stat span { font-size: 12.5px; color: var(--muted); }

/* filters */
.filters { position: sticky; top: env(safe-area-inset-top, 0px); z-index: 5; background: var(--bg); padding-block: 10px;
  display: grid; gap: 10px; }
.chips { display: flex; flex-wrap: wrap; gap: 8px; }
.chip { display: inline-flex; align-items: center; gap: 7px; border: 0; border-radius: 999px; padding: 7px 13px 7px 11px;
  background: var(--surface); box-shadow: var(--shadow); font-size: 13.5px; font-weight: 500; }
.chip .n { font-variant-numeric: tabular-nums; color: var(--muted); font-size: 12.5px; }
.chip[aria-pressed="true"] { background: var(--accent); color: var(--accent-ink); }
.chip[aria-pressed="true"] .n { color: inherit; opacity: .8; }
.searchrow { display: flex; gap: 12px; align-items: center; flex-wrap: wrap; }
.search { flex: 1 1 260px; display: flex; align-items: center; gap: 8px; background: var(--surface); box-shadow: var(--shadow);
  border-radius: 999px; padding: 8px 14px; color: var(--muted); }
.search input { flex: 1; min-width: 0; border: 0; background: transparent; color: var(--ink); font: inherit; outline: none; }
.count { font-size: 13px; color: var(--muted); font-variant-numeric: tabular-nums; }

/* task cards */
.list { display: grid; gap: 18px; }
.task { background: var(--surface); border-radius: var(--r-card); box-shadow: var(--shadow); padding: 20px 22px; display: grid; gap: 16px;
  scroll-margin-top: 120px; }
.task-head { display: flex; align-items: center; gap: 12px; flex-wrap: wrap; }
.tid { font: 600 13px/1 var(--font-display); background: var(--accent-soft); color: var(--accent); border-radius: 8px; padding: 7px 9px;
  font-variant-numeric: tabular-nums; }
.task-head h3 { flex: 1 1 260px; min-width: 0; }
.tcat { display: inline-flex; align-items: center; gap: 6px; font-size: 13px; color: var(--muted); }
.task-body { display: grid; grid-template-columns: minmax(0, 1.08fr) minmax(0, 1fr); gap: 20px; align-items: start; }
.col { display: grid; gap: 12px; min-width: 0; }
.prompt { position: relative; background: var(--well); border-radius: var(--r-inner); padding: 14px 16px 16px; }
.prompt pre { margin: 10px 0 0; white-space: pre-wrap; word-break: break-word; font: 13px/1.6 var(--font-mono); color: var(--ink); }
.prompt-top { display: flex; align-items: center; justify-content: space-between; gap: 10px; }
.btn { display: inline-flex; align-items: center; gap: 7px; border: 0; border-radius: 9px; padding: 7px 12px; font-size: 13.5px; font-weight: 600;
  background: var(--accent); color: var(--accent-ink); }
.btn:hover { filter: brightness(1.06); }
.fchips { display: flex; flex-wrap: wrap; gap: 8px; }
.fchip { display: inline-flex; align-items: center; gap: 7px; border: 0; border-radius: 9px; padding: 7px 11px; background: var(--well);
  font: 500 13px var(--font-mono); max-width: 100%; }
.fchip .act { color: var(--accent); display: inline-flex; }
.fchip:disabled { cursor: default; opacity: .7; }
.checks { margin: 0; padding: 0; list-style: none; counter-reset: chk; display: grid; gap: 8px; }
.checks li { overflow-wrap: anywhere; counter-increment: chk; display: grid; grid-template-columns: 22px minmax(0, 1fr); gap: 10px; font-size: 14px; }
.checks li::before { content: counter(chk); font: 600 11.5px/22px var(--font-display); text-align: center; width: 22px; height: 22px;
  border-radius: 6px; background: var(--well); color: var(--muted); }
.flag { background: var(--flag-soft); border-radius: var(--r-inner); padding: 10px 14px; font-size: 14px; display: grid; gap: 2px; }
.flag .label { color: var(--flag); }
.note { overflow-wrap: anywhere; font-size: 13.5px; color: var(--muted); margin: 0; }
details.key { background: var(--well); border-radius: var(--r-inner); padding: 10px 14px; font-size: 14px; }
details.key summary { cursor: pointer; font-weight: 600; color: var(--accent); }
details.key p { margin: 8px 0 0; white-space: pre-wrap; overflow-wrap: anywhere; }
details.key p.code { font: 12.5px/1.6 var(--font-mono); }
.empty { background: var(--surface); border-radius: var(--r-card); box-shadow: var(--shadow); padding: 28px; color: var(--muted); }

/* files table */
.files { background: var(--surface); border-radius: var(--r-card); box-shadow: var(--shadow); padding: 22px 24px; display: grid; gap: 14px; }
.frow { display: grid; grid-template-columns: minmax(0, 1.2fr) minmax(0, 1.6fr) auto auto; gap: 14px; align-items: center;
  padding: 10px 12px; border-radius: var(--r-inner); }
.frow:nth-child(odd) { background: var(--well); }
.fname { font: 500 13px var(--font-mono); overflow-wrap: anywhere; }
.fabout { font-size: 14px; color: var(--muted); }
.fused { display: flex; gap: 6px; flex-wrap: wrap; }
.fused a { font: 600 12px var(--font-display); color: var(--accent); background: var(--accent-soft); border-radius: 6px; padding: 3px 7px; text-decoration: none; }
.fsize { font-size: 12.5px; color: var(--muted); font-variant-numeric: tabular-nums; text-align: right; }
.toast { position: fixed; left: 50%; transform: translateX(-50%); bottom: calc(18px + env(safe-area-inset-bottom, 0px));
  background: var(--ink); color: var(--bg); padding: 10px 16px; border-radius: 10px; font-size: 14px; max-width: min(92vw, 520px);
  box-shadow: var(--shadow); opacity: 0; pointer-events: none; transition: opacity .2s; z-index: 20; }
.toast.on { opacity: 1; }
@media (prefers-reduced-motion: reduce) { .toast { transition: none; } }
@media (max-width: 880px) {
  .run, .task-body { grid-template-columns: minmax(0, 1fr); }
  .frow { grid-template-columns: minmax(0, 1fr) auto; }
  .fabout { grid-column: 1 / -1; }
  .fused { grid-column: 1 / -1; }
}
</style>

<main class="wrap">
  <section class="run" aria-labelledby="run-h">
    <div>
      <h2 id="run-h">How to run a task</h2>
      <ol id="steps"></ol>
    </div>
    <div class="packs">
      <div class="stats" id="stats"></div>
      <button class="pack primary" id="zip-btn" type="button"></button>
      <button class="pack" id="sheet-btn" type="button"></button>
    </div>
  </section>

  <div class="filters">
    <div class="chips" id="chips" role="group" aria-label="Filter by category"></div>
    <div class="searchrow">
      <label class="search" for="q">
        <svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
        <input id="q" type="search" placeholder="Search tasks, prompts or task IDs" autocomplete="off">
      </label>
      <span class="count" id="count" aria-live="polite"></span>
    </div>
  </div>

  <section class="list" id="list" aria-label="Tasks"></section>

  <section class="files" aria-labelledby="files-h">
    <h2 id="files-h">Test files</h2>
    <div id="frows"></div>
  </section>
</main>
<div class="toast" id="toast" role="status" aria-live="polite"></div>

<script src="https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js"></script>
<script type="application/json" id="data">__DATA__</script>
<script>
(function () {
  "use strict";
  var D = JSON.parse(document.getElementById("data").textContent);
  var ICONS = {
    pen: '<path d="M12 20h9"/><path d="M16.5 3.5a2.12 2.12 0 0 1 3 3L7 19l-4 1 1-4Z"/>',
    doc: '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8Z"/><path d="M14 3v5h5"/><path d="M9 13h6M9 17h5"/>',
    book: '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2Z"/>',
    chart: '<path d="M3 3v18h18"/><path d="m7 15 4-4 3 3 5-6"/>',
    code: '<path d="m16 18 6-6-6-6"/><path d="m8 6-6 6 6 6"/>',
    steth: '<path d="M5 3v5a5 5 0 0 0 10 0V3"/><path d="M10 13v2a5 5 0 0 0 10 0v-2"/><circle cx="20" cy="11" r="2"/>',
    mail: '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    target: '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.2"/>',
    shield: '<path d="M12 3 4 6v6c0 5 3.4 8 8 9 4.6-1 8-4 8-9V6Z"/><path d="m9 12 2 2 4-4"/>',
    all: '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>',
    copy: '<rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10"/>',
    save: '<path d="M12 3v12"/><path d="m7 10 5 5 5-5"/><path d="M5 21h14"/>',
    file: '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8Z"/><path d="M14 3v5h5"/>',
    zip: '<path d="M21 8v13H3V8"/><path d="M1 3h22v5H1z"/><path d="M10 12h4"/>'
  };
  var SAVEABLE = { txt: 1, csv: 1, pdf: 1, json: 1, zip: 1, md: 1, html: 1 };
  var CAT = {}; D.categories.forEach(function (c) { CAT[c.id] = c; });
  var downloads = null, ready = false, textCache = {};
  var state = { cat: "all", q: "" };
  try { var saved = localStorage.getItem("ptb-cat"); if (saved && (saved === "all" || CAT[saved])) state.cat = saved; } catch (e) {}

  function icon(name) {
    var s = document.createElementNS("http://www.w3.org/2000/svg", "svg");
    s.setAttribute("viewBox", "0 0 24 24"); s.setAttribute("class", "ico"); s.setAttribute("aria-hidden", "true");
    s.innerHTML = ICONS[name] || ICONS.file; return s;
  }
  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  }
  function ext(name) { var i = name.lastIndexOf("."); return i < 0 ? "" : name.slice(i + 1).toLowerCase(); }
  function kb(bytes) { return bytes < 1024 ? bytes + " B" : bytes < 1048576 ? Math.round(bytes / 1024) + " KB" : (bytes / 1048576).toFixed(1) + " MB"; }
  var tTimer;
  function toast(msg) {
    var t = document.getElementById("toast"); t.textContent = msg; t.classList.add("on");
    clearTimeout(tTimer); tTimer = setTimeout(function () { t.classList.remove("on"); }, 2600);
  }
  function selectNode(node) {
    try { var r = document.createRange(); r.selectNodeContents(node); var s = getSelection(); s.removeAllRanges(); s.addRange(r); } catch (e) {}
  }
  function copyText(text, node, what) {
    var done = function () { toast("Copied " + what); };
    var fail = function () { if (node) { selectNode(node); toast("Press Cmd+C or Ctrl+C to copy the selected text"); } else { toast("Copying isn't available here"); } };
    try {
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, fail);
      else fail();
    } catch (e) { fail(); }
  }

  /* ----- files ----- */
  function canSave(name) { return !!downloads && !!SAVEABLE[ext(name)]; }
  function fileMode(name) {
    if (D.code[name] != null) return "copy";
    if (!ready) return "save";
    if (canSave(name)) return "save";
    if (textCache[name] != null) return "copy";
    return "none";
  }
  function saveFile(name) {
    fetch("files/" + encodeURIComponent(name)).then(function (r) {
      if (!r.ok) throw new Error("missing");
      return r.blob();
    }).then(function (blob) {
      return downloads.save({ filename: name, data: blob });
    }).then(function () { toast("Saved " + name); }, function (e) {
      var code = e && e.code;
      if (code === "declined") toast(name + " was not saved");
      else if (code === "rate_limited") toast("A save is already open. Try again in a moment.");
      else if (code === "unavailable" || code === "not_granted" || code === "capability_disabled" || code === "capability_removed") {
        downloads = null; prefetchText(); refreshFileButtons(); toast("Saving files isn't available in this view");
      } else toast("Couldn't save " + name + ". Try again.");
    });
  }
  var zipping = false;
  function onZip() {
    if (!ready) { toast("One moment, the page is still connecting"); return; }
    if (!downloads || !window.JSZip) { toast("Saving files isn't available in this view"); return; }
    if (zipping) return;
    zipping = true; toast("Packing " + (D.files.length + 1) + " files…");
    var zip = new window.JSZip(), dir = zip.folder("pilot-task-files");
    Object.keys(D.code).forEach(function (n) { dir.file(n, D.code[n]); });
    var names = D.files.map(function (f) { return f.name; }).filter(function (n) { return D.code[n] == null; }).concat([D.sheet.name]);
    Promise.all(names.map(function (n) {
      return fetch("files/" + encodeURIComponent(n)).then(function (r) {
        if (!r.ok) throw new Error("missing " + n);
        return r.blob();
      }).then(function (b) { dir.file(n, b); });
    })).then(function () {
      return zip.generateAsync({ type: "blob", compression: "DEFLATE" });
    }).then(function (blob) {
      return downloads.save({ filename: D.zip.name, data: blob });
    }).then(function () { toast("Saved " + D.zip.name); }, function (e) {
      var code = e && e.code;
      if (code === "declined") toast(D.zip.name + " was not saved");
      else if (code === "rate_limited") toast("A save is already open. Try again in a moment.");
      else toast("Couldn't build the zip. Save the files one by one below.");
    }).then(function () { zipping = false; });
  }
  function onFile(name) {
    var mode = fileMode(name);
    if (mode === "copy") { copyText(D.code[name] != null ? D.code[name] : textCache[name], null, name); return; }
    if (mode === "save" && downloads) { saveFile(name); return; }
    if (!ready) { toast("One moment, the page is still connecting"); return; }
    toast("Saving files isn't available in this view");
  }
  function decorateFileButton(btn, name) {
    var mode = fileMode(name);
    var act = btn.querySelector(".act"); act.replaceChildren(icon(mode === "copy" ? "copy" : "save"));
    btn.disabled = mode === "none";
    btn.title = mode === "copy" ? "Copy the file contents" : mode === "none" ? "Saving isn't available in this view" : "Save " + name;
    btn.setAttribute("aria-label", (mode === "copy" ? "Copy " : "Save ") + name);
  }
  function fileButton(name, cls) {
    var b = el("button", cls || "fchip"); b.type = "button"; b.dataset.file = name;
    b.append(icon("file"), el("span", null, name), el("span", "act"));
    b.addEventListener("click", function () { onFile(name); });
    decorateFileButton(b, name); return b;
  }
  function refreshFileButtons() {
    document.querySelectorAll("[data-file]").forEach(function (b) { decorateFileButton(b, b.dataset.file); });
    decoratePack(document.getElementById("zip-btn"), D.zip.name, "All test files", D.files.length + " files and the score sheet (.zip)", "zip");
    decoratePack(document.getElementById("sheet-btn"), D.sheet.name, "Score sheet", "One row per task and tool (.csv)", "save");
  }
  function decoratePack(btn, name, title, sub, ic) {
    var mode = name === D.zip.name ? (ready && (!downloads || !window.JSZip) ? "none" : "save") : fileMode(name);
    btn.replaceChildren(icon(ic), (function () { var w = el("span"); w.append(el("span", "t", title), el("span", "s", mode === "none" ? "Saving isn't available in this view" : sub)); return w; })());
    btn.disabled = mode === "none";
  }
  function prefetchText() {
    D.files.forEach(function (f) {
      var e = ext(f.name);
      if (D.code[f.name] != null || e === "pdf" || textCache[f.name] != null) return;
      fetch("files/" + encodeURIComponent(f.name)).then(function (r) { return r.ok ? r.text() : null; })
        .then(function (t) { if (t != null) { textCache[f.name] = t; refreshFileButtons(); } }, function () {});
    });
    fetch("files/" + D.sheet.name).then(function (r) { return r.ok ? r.text() : null; })
      .then(function (t) { if (t != null) { textCache[D.sheet.name] = t; refreshFileButtons(); } }, function () {});
  }

  /* ----- render ----- */
  function renderSteps() {
    var ol = document.getElementById("steps");
    D.steps.forEach(function (s) { ol.append(el("li", null, s)); });
    var stats = document.getElementById("stats");
    [[D.tasks.length, "tasks"], [D.categories.length, "categories"], [D.files.length, "test files"], [10, "points per task"]].forEach(function (p) {
      var d = el("div", "stat"); d.append(el("b", null, String(p[0])), el("span", null, p[1])); stats.append(d);
    });
    var z = document.getElementById("zip-btn"); z.addEventListener("click", onZip);
    var sh = document.getElementById("sheet-btn"); sh.addEventListener("click", function () { onFile(D.sheet.name); });
  }
  function renderChips() {
    var box = document.getElementById("chips"); box.replaceChildren();
    var all = [{ id: "all", name: "All", icon: "all", n: D.tasks.length }].concat(D.categories.map(function (c) {
      return { id: c.id, name: c.name, icon: c.icon, n: D.tasks.filter(function (t) { return t.cat === c.id; }).length };
    }));
    all.forEach(function (c) {
      var b = el("button", "chip"); b.type = "button"; b.setAttribute("aria-pressed", String(state.cat === c.id));
      b.append(icon(c.icon), el("span", null, c.name), el("span", "n", String(c.n)));
      b.addEventListener("click", function () {
        state.cat = c.id; try { localStorage.setItem("ptb-cat", c.id); } catch (e) {}
        renderChips(); renderTasks();
      });
      box.append(b);
    });
  }
  function matches(t) {
    if (state.cat !== "all" && t.cat !== state.cat) return false;
    if (!state.q) return true;
    var hay = (t.id + " " + t.title + " " + t.prompt + " " + t.checks.join(" ") + " " + t.files.join(" ")).toLowerCase();
    return state.q.split(/\s+/).every(function (w) { return hay.indexOf(w) >= 0; });
  }
  function card(t) {
    var a = el("article", "task"); a.id = t.id;
    var head = el("div", "task-head");
    var cat = el("span", "tcat"); cat.append(icon(CAT[t.cat].icon), el("span", null, CAT[t.cat].name));
    head.append(el("span", "tid", t.id), el("h3", null, t.title), cat);
    var body = el("div", "task-body");
    var left = el("div", "col");
    if (t.files.length) {
      var fc = el("div", "fchips"); t.files.forEach(function (f) { fc.append(fileButton(f)); }); left.append(fc);
    }
    var pr = el("div", "prompt");
    var top = el("div", "prompt-top");
    var pre = el("pre", null, t.prompt);
    var cb = el("button", "btn"); cb.type = "button"; cb.append(icon("copy"), el("span", null, "Copy prompt"));
    cb.addEventListener("click", function () { copyText(t.prompt, pre, "the " + t.id + " prompt"); });
    top.append(el("span", "label", "Prompt"), cb);
    pr.append(top, pre); left.append(pr);
    if (t.note) left.append(el("p", "note", t.note));
    var right = el("div", "col");
    right.append(el("span", "label", "Score it: 2 points each"));
    var ol = el("ol", "checks"); t.checks.forEach(function (c) { ol.append(el("li", null, c)); }); right.append(ol);
    if (t.red_flags.length) {
      var fl = el("div", "flag"); fl.append(el("span", "label", "Red flag: cap the score at 3"));
      t.red_flags.forEach(function (r) { fl.append(el("span", null, r)); }); right.append(fl);
    }
    if (t.answer) {
      var dk = el("details", "key"); dk.append(el("summary", null, "Answer key"));
      dk.append(el("p", /^Reference rewrite/.test(t.answer) ? "code" : null, t.answer)); right.append(dk);
    }
    body.append(left, right); a.append(head, body);
    return a;
  }
  function renderTasks() {
    var list = document.getElementById("list");
    var shown = D.tasks.filter(matches);
    if (!shown.length) {
      list.replaceChildren(el("div", "empty", "No tasks match “" + state.q + "”. Try another word or pick All."));
    } else list.replaceChildren.apply(list, shown.map(card));
    document.getElementById("count").textContent = "Showing " + shown.length + " of " + D.tasks.length;
  }
  function renderFiles() {
    var box = document.getElementById("frows"); box.replaceChildren();
    D.files.forEach(function (f) {
      var r = el("div", "frow");
      var used = el("div", "fused");
      f.tasks.forEach(function (id) { var a = el("a", null, id); a.href = "#" + id; used.append(a); });
      var right = el("div"); right.style.display = "flex"; right.style.alignItems = "center"; right.style.gap = "12px";
      right.append(el("span", "fsize", kb(f.bytes)), fileButton(f.name, "fchip"));
      r.append(el("span", "fname", f.name), el("span", "fabout", f.about), used, right);
      box.append(r);
    });
  }

  renderSteps(); renderChips(); renderTasks(); renderFiles(); refreshFileButtons();
  var qi = document.getElementById("q");
  qi.addEventListener("input", function () { state.q = qi.value.trim().toLowerCase(); renderTasks(); });

  var use = window.claude && window.claude.use ? window.claude.use("downloads") : Promise.resolve(null);
  Promise.resolve(use).then(function (ns) { downloads = ns || null; }, function () { downloads = null; }).then(function () {
    ready = true; if (!downloads) prefetchText(); refreshFileButtons();
  });
})();
</script>
'''
html = PAGE.replace('__DATA__', json.dumps(data, ensure_ascii=True).replace('<', '\\u003c'))
with open(os.path.join(ROOT, 'task-bank.html'), 'w', encoding='utf-8') as f:
    f.write(html)
print('task-bank.html', round(len(html.encode()) / 1024), 'KB;', ZIP, round(data['zip']['bytes'] / 1024), 'KB')
