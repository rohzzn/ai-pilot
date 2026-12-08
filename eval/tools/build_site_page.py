#!/usr/bin/env python3
"""Adds the task bank to the local AI Pilot site (ai-pilot-atlas/):
- writes tasks.html in the site's own style, with direct file downloads
- copies the test files to ai-pilot-atlas/files/
- adds a Tasks icon to every page's top-right nav and a Tasks card on the home page (idempotent)
Run: python3 -I eval/tools/build_site_page.py
"""
import json, os, re, shutil

EVAL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(os.path.dirname(EVAL), 'ai-pilot-atlas')
data = json.load(open(os.path.join(EVAL, 'tasks.json')))

# ---- files
dst = os.path.join(SITE, 'files')
os.makedirs(dst, exist_ok=True)
for name in [f['name'] for f in data['files']] + ['score_sheet.csv', 'pilot-task-files.zip']:
    shutil.copy2(os.path.join(EVAL, 'files', name), os.path.join(dst, name))
data['zip'] = {'name': 'pilot-task-files.zip', 'bytes': os.path.getsize(os.path.join(dst, 'pilot-task-files.zip'))}
data['sheet'] = {'name': 'score_sheet.csv', 'bytes': os.path.getsize(os.path.join(dst, 'score_sheet.csv'))}

NAVI = ('display: inline-flex; align-items: center; justify-content: center; width: 44px; height: 44px; '
        'border-radius: 14px; background: #F4F4F2')
TASKS_SVG = ('<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
             'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="5" y="4.5" width="14" height="16.5" rx="2"/>'
             '<path d="M9 4.5V3h6v1.5"/><path d="m9 13 2 2 4-4"/></svg>')
TASKS_NAV = (f'<a href="tasks.html" class="navi" aria-label="Tasks" title="Tasks" style="{NAVI}; color: #3F3F46">'
             + TASKS_SVG.format(s=20) + '</a>')
HOME_NAV = (f'<a href="index.html" class="navi" aria-label="Home" title="Home" style="{NAVI}; color: #3F3F46"><svg width="20" height="20" '
            'viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" '
            'aria-hidden="true"><path d="M4 10.5 12 4l8 6.5V19a1.5 1.5 0 0 1-1.5 1.5H15v-6H9v6H5.5A1.5 1.5 0 0 1 4 19z"/></svg></a>')
COMPARE_NAV = (f'<a href="compare.html" class="navi" aria-label="Compare" title="Compare" style="{NAVI}; color: #3F3F46"><svg width="20" '
               'height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
               'stroke-linejoin="round" aria-hidden="true"><rect x="3.5" y="4" width="7" height="16" rx="2"/><rect x="13.5" y="4" '
               'width="7" height="16" rx="2"/></svg></a>')
AI_NAV = ''.join(
    f'<a href="{href}" class="navi" aria-label="{label}" title="{label}" style="{NAVI}"><img src="logos/{logo}" alt="" '
    f'style="width: {w}px; height: {h}px; object-fit: contain"></a>\n        '
    for href, label, logo, w, h in [('claude.html', 'Claude', 'claude.png', 22, 22), ('chatgpt.html', 'ChatGPT', 'openai.png', 22, 22),
                                    ('copilot.html', 'Microsoft 365 Copilot', 'copilot.png', 22, 22),
                                    ('quick.html', 'AWS Quick', 'aws.png', 28, 20), ('gemini.html', 'Google Gemini', 'gemini.png', 22, 22)])

# ---- 1. nav icon on every existing page
for page in ['index.html', 'compare.html', 'claude.html', 'chatgpt.html', 'copilot.html', 'quick.html', 'gemini.html']:
    p = os.path.join(SITE, page)
    s = open(p, encoding='utf-8').read()
    if 'href="tasks.html" class="navi"' in s:
        continue
    m = re.search(r'<a href="compare\.html" class="navi".*?</a>', s, re.S) or re.search(r'<a href="index\.html" class="navi".*?</a>', s, re.S)
    assert m, page
    s = s[:m.end()] + '\n        ' + TASKS_NAV + s[m.end():]
    open(p, 'w', encoding='utf-8').write(s)

# ---- 2. Tasks card on the home page, under the Compare card
CAT_ICON = {
    'pen': '<path d="M12 20h9"/><path d="M16.5 3.5a2.12 2.12 0 0 1 3 3L7 19l-4 1 1-4Z"/>',
    'doc': '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8Z"/><path d="M14 3v5h5"/><path d="M9 13h6M9 17h5"/>',
    'book': '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2Z"/>',
    'chart': '<path d="M3 3v18h18"/><path d="m7 15 4-4 3 3 5-6"/>',
    'code': '<path d="m16 18 6-6-6-6"/><path d="m8 6-6 6 6 6"/>',
    'steth': '<path d="M5 3v5a5 5 0 0 0 10 0V3"/><path d="M10 13v2a5 5 0 0 0 10 0v-2"/><circle cx="20" cy="11" r="2"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    'target': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.2"/>',
    'shield': '<path d="M12 3 4 6v6c0 5 3.4 8 8 9 4.6-1 8-4 8-9V6Z"/><path d="m9 12 2 2 4-4"/>',
}


def svg(path, size):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{path}</svg>')


idx = os.path.join(SITE, 'index.html')
s = open(idx, encoding='utf-8').read()
if 'href="tasks.html" class="card"' not in s:
    chip = 'font-size: 13px; font-weight: 600; padding: 4px 12px; border-radius: 999px; background: #FFFFFF; color: #3F3F46'
    tile = ('width: 48px; height: 48px; border-radius: 14px; background: #FFFFFF; color: #3F3F46; display: inline-flex; '
            'align-items: center; justify-content: center')
    tiles = ''.join(f'\n          <span style="{tile}">{svg(CAT_ICON[k], 22)}</span>' for k in ('pen', 'chart', 'code', 'steth', 'shield'))
    card = f'''
  <section>
    <div style="max-width: 1320px; margin: 0 auto; padding: 0 clamp(16px, 4vw, 40px) 16px">
      <a href="tasks.html" class="card" style="display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 24px 32px; padding: 32px; border-radius: 28px; background: #F1F1EE; text-decoration: none; color: #18181B">
        <span style="display: flex; align-items: center; gap: 20px; min-width: 0">
          <span style="width: 72px; height: 72px; flex-shrink: 0; border-radius: 22px; background: #18181B; color: #FFFFFF; display: inline-flex; align-items: center; justify-content: center">{TASKS_SVG.format(s=32)}</span>
          <span style="min-width: 0">
            <span style="display: block; font-family: Poppins, sans-serif; font-size: clamp(32px, 3.6vw, 48px); font-weight: 700; letter-spacing: -0.03em; line-height: 1.05">Tasks</span>
            <span style="display: flex; flex-wrap: wrap; gap: 6px; margin-top: 10px">
              <span style="{chip}">{len(data['tasks'])} test tasks</span>
              <span style="{chip}">Scoring guides</span>
              <span style="{chip}">Test files</span>
            </span>
          </span>
        </span>
        <span style="display: flex; flex-wrap: wrap; align-items: center; gap: 8px">{tiles}
          <span style="width: 48px; height: 48px; border-radius: 50%; background: #18181B; color: #FFFFFF; display: inline-flex; align-items: center; justify-content: center"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span>
        </span>
      </a>
    </div>
  </section>
'''
    m = re.search(r'<a href="compare\.html" class="card".*?</section>', s, re.S)
    assert m
    s = s[:m.end()] + '\n' + card + s[m.end():]
    open(idx, 'w', encoding='utf-8').write(s)

# ---- 3. tasks.html
PAGE = r'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Tasks · AI Pilot</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&amp;family=Plus+Jakarta+Sans:wght@400;500;600;700&amp;display=swap">
<style>
body{margin:0;background:#FFFFFF}
html{scroll-behavior:smooth}
a{color:#18181B}a:hover{color:#3F3F46}
a:focus-visible,button:focus-visible,input:focus-visible,summary:focus-visible{outline:2px solid #18181B;outline-offset:3px}
::selection{background:#18181B;color:#FFFFFF}
.navi{transition:background .15s ease}.navi:hover{background:#E9E9E5 !important}
*{box-sizing:border-box}
.page{font-family:'Plus Jakarta Sans','Segoe UI',Helvetica,Arial,sans-serif;color:#18181B;background:#FFFFFF;font-size:15px;line-height:1.6;-webkit-font-smoothing:antialiased}
.wrap{max-width:1320px;margin:0 auto;padding-left:clamp(16px,4vw,40px);padding-right:clamp(16px,4vw,40px)}
h1{margin:0;font-family:Poppins,sans-serif;font-size:clamp(44px,6vw,80px);font-weight:700;letter-spacing:-0.035em;line-height:1.02}
h2{margin:0;font-family:Poppins,sans-serif;font-size:clamp(26px,3vw,34px);font-weight:600;letter-spacing:-0.02em;line-height:1.2}
h3{margin:0;font-family:Poppins,sans-serif;font-size:20px;font-weight:600;letter-spacing:-0.01em;line-height:1.3;text-wrap:balance}
.label{font-size:12px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:#63636B}
.ico{width:18px;height:18px;flex:none;stroke:currentColor;fill:none;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.run{margin-top:26px;display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr);gap:32px;padding:32px;border-radius:28px;background:#F1F1EE}
.run h2{font-size:24px}
.steps{margin:16px 0 0;padding:0;list-style:none;counter-reset:st;display:grid;gap:10px}
.steps li{counter-increment:st;display:grid;grid-template-columns:28px minmax(0,1fr);gap:12px;color:#3F3F46}
.steps li::before{content:counter(st);width:28px;height:28px;border-radius:50%;background:#FFFFFF;color:#18181B;font:600 13px/28px Poppins,sans-serif;text-align:center}
.side{display:grid;gap:12px;align-content:start}
.stats{display:flex;flex-wrap:wrap;gap:8px 24px;margin-bottom:6px}
.stat{font-size:13px;color:#63636B}
.stat b{display:block;font-family:Poppins,sans-serif;font-size:28px;font-weight:600;color:#18181B;line-height:1.2;font-variant-numeric:tabular-nums}
.pack{display:flex;align-items:center;gap:14px;padding:16px 18px;border-radius:18px;background:#FFFFFF;text-decoration:none;color:#18181B;transition:transform .15s ease}
.pack:hover{transform:translateY(-2px);color:#18181B}
.pack.primary{background:#18181B;color:#FFFFFF}.pack.primary:hover{color:#FFFFFF}
.pack .t{display:block;font-family:Poppins,sans-serif;font-weight:600;font-size:16px}
.pack .s{display:block;font-size:13px;opacity:.75}
.filters{position:sticky;top:0;z-index:3;background:#FFFFFF;padding-top:14px;padding-bottom:14px;margin-top:20px;display:grid;gap:12px}
.pills{display:flex;flex-wrap:wrap;gap:8px}
.pill{display:inline-flex;align-items:center;gap:8px;min-height:40px;padding:0 16px 0 13px;border:0;border-radius:999px;background:#F4F4F2;color:#3F3F46;font:500 14px Poppins,sans-serif;cursor:pointer;transition:background .15s ease}
.pill:hover{background:#E9E9E5}
.pill img{width:16px;height:16px;object-fit:contain}
.pill .n{font-variant-numeric:tabular-nums;opacity:.6;font-size:13px}
.pill[aria-pressed="true"]{background:#18181B;color:#FFFFFF}
.searchrow{display:flex;flex-wrap:wrap;gap:12px;align-items:center}
.search{flex:1 1 280px;display:flex;align-items:center;gap:10px;min-height:44px;padding:0 18px;border-radius:999px;background:#F4F4F2;color:#63636B}
.search input{flex:1;min-width:0;border:0;background:transparent;font:inherit;color:#18181B;outline:none}
.count{font-size:13px;color:#63636B;font-variant-numeric:tabular-nums}
.list{display:grid;gap:16px;padding-top:6px}
.task{padding:28px;border-radius:24px;background:#F6F6F4;display:grid;gap:18px;scroll-margin-top:150px}
.head{display:flex;flex-wrap:wrap;align-items:center;gap:12px}
.tid{font:600 13px/1 Poppins,sans-serif;background:#FFFFFF;border-radius:10px;padding:8px 10px;font-variant-numeric:tabular-nums}
.head h3{flex:1 1 280px;min-width:0}
.tcat{display:inline-flex;align-items:center;gap:7px;font-size:13px;color:#63636B}
.tcat img{width:16px;height:16px;object-fit:contain}
.body{display:grid;grid-template-columns:minmax(0,1.08fr) minmax(0,1fr);gap:22px;align-items:start}
.col{display:grid;gap:12px;min-width:0}
.fchips{display:flex;flex-wrap:wrap;gap:8px}
.fchip{display:inline-flex;align-items:center;gap:8px;max-width:100%;padding:8px 12px;border-radius:12px;background:#FFFFFF;color:#18181B;text-decoration:none;font:500 13px ui-monospace,'SF Mono',Menlo,Consolas,monospace;overflow-wrap:anywhere;transition:background .15s ease}
.fchip:hover{background:#ECECE8;color:#18181B}
.fchip img{width:16px;height:16px;object-fit:contain}
.prompt{background:#FFFFFF;border-radius:18px;padding:16px 18px 18px}
.ptop{display:flex;align-items:center;justify-content:space-between;gap:10px}
.prompt pre{margin:12px 0 0;white-space:pre-wrap;word-break:break-word;font:13px/1.65 ui-monospace,'SF Mono',Menlo,Consolas,monospace;color:#18181B}
.btn{display:inline-flex;align-items:center;gap:7px;border:0;border-radius:12px;padding:8px 14px;background:#18181B;color:#FFFFFF;font:600 13.5px 'Plus Jakarta Sans',sans-serif;cursor:pointer}
.btn:hover{background:#3F3F46}
.note{margin:0;font-size:13.5px;color:#63636B;overflow-wrap:anywhere}
.checks{margin:0;padding:0;list-style:none;counter-reset:ck;display:grid;gap:9px}
.checks li{counter-increment:ck;display:grid;grid-template-columns:24px minmax(0,1fr);gap:10px;font-size:14.5px;color:#27272A;overflow-wrap:anywhere}
.checks li::before{content:counter(ck);width:24px;height:24px;border-radius:8px;background:#FFFFFF;color:#63636B;font:600 12px/24px Poppins,sans-serif;text-align:center}
.flag{display:grid;gap:3px;padding:12px 16px;border-radius:16px;background:#FBEAE8;font-size:14px;color:#27272A}
.flag .label{color:#9F1D1D}
details.key{padding:12px 16px;border-radius:16px;background:#FFFFFF;font-size:14px}
details.key summary{cursor:pointer;font-weight:600}
details.key p{margin:8px 0 0;white-space:pre-wrap;overflow-wrap:anywhere;color:#3F3F46}
details.key p.code{font:12.5px/1.6 ui-monospace,'SF Mono',Menlo,Consolas,monospace}
.empty{padding:32px;border-radius:24px;background:#F6F6F4;color:#63636B}
.files{margin-top:56px}
.ftable{margin-top:18px;display:grid;gap:6px}
.frow{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1.7fr) minmax(0,.9fr) auto;gap:16px;align-items:center;padding:12px 16px;border-radius:16px;background:#F6F6F4}
.fname{font:500 13px ui-monospace,'SF Mono',Menlo,Consolas,monospace;overflow-wrap:anywhere}
.fabout{font-size:14px;color:#3F3F46}
.fused{display:flex;flex-wrap:wrap;gap:6px}
.fused a{font:600 12px Poppins,sans-serif;text-decoration:none;background:#FFFFFF;border-radius:8px;padding:3px 8px}
.dl{display:inline-flex;align-items:center;gap:7px;padding:8px 12px;border-radius:12px;background:#FFFFFF;text-decoration:none;font-size:13px;font-weight:600;white-space:nowrap}
.dl:hover{background:#ECECE8}
.dl .sz{font-weight:500;color:#63636B;font-variant-numeric:tabular-nums}
.toast{position:fixed;left:50%;bottom:20px;transform:translateX(-50%);max-width:min(92vw,520px);padding:10px 16px;border-radius:12px;background:#18181B;color:#FFFFFF;font-size:14px;opacity:0;pointer-events:none;transition:opacity .2s;z-index:10}
.toast.on{opacity:1}
@media (prefers-reduced-motion: reduce){.toast,.pack,.navi{transition:none}html{scroll-behavior:auto}}
@media (max-width: 920px){.run,.body{grid-template-columns:minmax(0,1fr)}.frow{grid-template-columns:minmax(0,1fr) auto}.fabout,.fused{grid-column:1/-1}}
</style>
<style>[hidden]{display:none !important}</style>
</head>
<body>
<div class="page">

  <header>
    <div style="max-width: 1320px; margin: 0 auto; padding: 20px clamp(16px, 4vw, 40px); display: flex; justify-content: flex-end">
      <nav aria-label="Pages" style="display: flex; flex-wrap: wrap; justify-content: flex-end; gap: 8px">
        __HOME__
        __COMPARE__
        __AINAV__</nav>
    </div>
  </header>

  <section class="wrap" style="padding-top: 24px">
    <h1>Tasks</h1>
    <div class="run">
      <div>
        <h2>How to run a task</h2>
        <ol class="steps" id="steps"></ol>
      </div>
      <div class="side">
        <div class="stats" id="stats"></div>
        <a class="pack primary" id="zip" download></a>
        <a class="pack" id="sheet" download></a>
      </div>
    </div>
  </section>

  <div class="filters wrap">
    <div class="pills" id="pills" role="group" aria-label="Filter by category"></div>
    <div class="searchrow">
      <label class="search" for="q">
        <svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
        <input id="q" type="search" placeholder="Search tasks, prompts or task IDs" autocomplete="off">
      </label>
      <span class="count" id="count" aria-live="polite"></span>
    </div>
  </div>

  <section class="wrap list" id="list" aria-label="Tasks"></section>

  <section class="wrap files" aria-labelledby="files-h">
    <h2 id="files-h">Test files</h2>
    <div class="ftable" id="ftable"></div>
  </section>

  <footer>
    <div style="max-width: 1320px; margin: 0 auto; padding: 32px clamp(16px, 4vw, 40px) 56px; font-size: 13px; line-height: 1.6; color: #63636B">
      <p style="margin: 0; max-width: 90ch">Built November 23, 2026. Every test file is fictional or synthetic, and the answer keys were computed from the files themselves. Citations in the answer keys were checked in PubMed.</p>
    </div>
  </footer>

</div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>

<script type="application/json" id="data">__DATA__</script>
<script>
(function () {
  "use strict";
  var D = JSON.parse(document.getElementById("data").textContent);
  var ICONS = __ICONS__;
  ICONS.all = '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>';
  ICONS.copy = '<rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10"/>';
  ICONS.save = '<path d="M12 3v12"/><path d="m7 10 5 5 5-5"/><path d="M5 21h14"/>';
  ICONS.file = '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8Z"/><path d="M14 3v5h5"/>';
  ICONS.zip = '<path d="M21 8v13H3V8"/><path d="M1 3h22v5H1z"/><path d="M10 12h4"/>';
  var LOGO = { M: "logos/microsoft.png" };
  var CAT = {}; D.categories.forEach(function (c) { CAT[c.id] = c; });
  var state = { cat: "all", q: "" };
  try { var sv = localStorage.getItem("aipilot-task-cat"); if (sv && (sv === "all" || CAT[sv])) state.cat = sv; } catch (e) {}

  function icon(name) {
    var s = document.createElementNS("http://www.w3.org/2000/svg", "svg");
    s.setAttribute("viewBox", "0 0 24 24"); s.setAttribute("class", "ico"); s.setAttribute("aria-hidden", "true");
    s.innerHTML = ICONS[name] || ICONS.file; return s;
  }
  function catMark(id) {
    if (LOGO[id]) { var i = document.createElement("img"); i.src = LOGO[id]; i.alt = ""; return i; }
    return icon(CAT[id].icon);
  }
  function el(tag, cls, text) { var n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; }
  function kb(b) { return b < 1024 ? b + " B" : b < 1048576 ? Math.round(b / 1024) + " KB" : (b / 1048576).toFixed(1) + " MB"; }
  function fileHref(n) { return "files/" + encodeURIComponent(n); }
  var tt;
  function toast(m) { var t = document.getElementById("toast"); t.textContent = m; t.classList.add("on"); clearTimeout(tt); tt = setTimeout(function () { t.classList.remove("on"); }, 2400); }
  function copyText(text, node, what) {
    function fail() {
      try { var r = document.createRange(); r.selectNodeContents(node); var s = getSelection(); s.removeAllRanges(); s.addRange(r); } catch (e) {}
      toast("Press Cmd+C or Ctrl+C to copy the selected text");
    }
    try { if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(function () { toast("Copied " + what); }, fail); else fail(); }
    catch (e) { fail(); }
  }
  function fileLink(n, cls) {
    var a = el("a", cls || "fchip"); a.href = fileHref(n); a.setAttribute("download", n); a.title = "Download " + n;
    if (/\.py$/.test(n)) { var im = document.createElement("img"); im.src = "logos/python.svg"; im.alt = ""; a.append(im); } else a.append(icon("file"));
    a.append(el("span", null, n)); return a;
  }

  function renderTop() {
    var ol = document.getElementById("steps"); D.steps.forEach(function (s) { ol.append(el("li", null, s)); });
    var st = document.getElementById("stats");
    [[D.tasks.length, "tasks"], [D.categories.length, "categories"], [D.files.length, "test files"], [10, "points per task"]].forEach(function (p) {
      var d = el("div", "stat"); d.append(el("b", null, String(p[0])), document.createTextNode(p[1])); st.append(d);
    });
    function pack(id, n, t, s, ic) {
      var a = document.getElementById(id); a.href = fileHref(n); a.setAttribute("download", n);
      var w = el("span"); w.append(el("span", "t", t), el("span", "s", s)); a.append(icon(ic), w);
    }
    pack("zip", D.zip.name, "All test files", D.files.length + " files and the score sheet, " + kb(D.zip.bytes) + " zip", "zip");
    pack("sheet", D.sheet.name, "Score sheet", "One row per task and tool (.csv)", "save");
  }
  function renderPills() {
    var box = document.getElementById("pills"); box.replaceChildren();
    [{ id: "all", name: "All", n: D.tasks.length }].concat(D.categories.map(function (c) {
      return { id: c.id, name: c.name, n: D.tasks.filter(function (t) { return t.cat === c.id; }).length };
    })).forEach(function (c) {
      var b = el("button", "pill"); b.type = "button"; b.setAttribute("aria-pressed", String(state.cat === c.id));
      b.append(c.id === "all" ? icon("all") : catMark(c.id), el("span", null, c.name), el("span", "n", String(c.n)));
      b.addEventListener("click", function () {
        state.cat = c.id; try { localStorage.setItem("aipilot-task-cat", c.id); } catch (e) {}
        renderPills(); renderTasks();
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
    var h = el("div", "head"); var c = el("span", "tcat"); c.append(catMark(t.cat), el("span", null, CAT[t.cat].name));
    h.append(el("span", "tid", t.id), el("h3", null, t.title), c);
    var body = el("div", "body"), L = el("div", "col"), R = el("div", "col");
    if (t.files.length) { var fc = el("div", "fchips"); t.files.forEach(function (f) { fc.append(fileLink(f)); }); L.append(fc); }
    var pr = el("div", "prompt"), top = el("div", "ptop"), pre = el("pre", null, t.prompt);
    var cb = el("button", "btn"); cb.type = "button"; cb.append(icon("copy"), el("span", null, "Copy prompt"));
    cb.addEventListener("click", function () { copyText(t.prompt, pre, "the " + t.id + " prompt"); });
    top.append(el("span", "label", "Prompt"), cb); pr.append(top, pre); L.append(pr);
    if (t.note) L.append(el("p", "note", t.note));
    R.append(el("span", "label", "Score it: 2 points each"));
    var ol = el("ol", "checks"); t.checks.forEach(function (x) { ol.append(el("li", null, x)); }); R.append(ol);
    if (t.red_flags.length) { var fl = el("div", "flag"); fl.append(el("span", "label", "Red flag: cap the score at 3")); t.red_flags.forEach(function (r) { fl.append(el("span", null, r)); }); R.append(fl); }
    if (t.answer) { var dk = el("details", "key"); dk.append(el("summary", null, "Answer key"), el("p", /^Reference rewrite/.test(t.answer) ? "code" : null, t.answer)); R.append(dk); }
    body.append(L, R); a.append(h, body); return a;
  }
  function renderTasks() {
    var list = document.getElementById("list"), shown = D.tasks.filter(matches);
    if (!shown.length) list.replaceChildren(el("div", "empty", "No tasks match “" + state.q + "”. Try another word or pick All."));
    else list.replaceChildren.apply(list, shown.map(card));
    document.getElementById("count").textContent = "Showing " + shown.length + " of " + D.tasks.length;
  }
  function renderFiles() {
    var box = document.getElementById("ftable");
    D.files.forEach(function (f) {
      var r = el("div", "frow"), used = el("div", "fused");
      f.tasks.forEach(function (id) { var a = el("a", null, id); a.href = "#" + id; a.addEventListener("click", function () { if (state.cat !== "all") { state.cat = "all"; renderPills(); renderTasks(); } }); used.append(a); });
      var dl = el("a", "dl"); dl.href = fileHref(f.name); dl.setAttribute("download", f.name);
      dl.append(icon("save"), el("span", null, "Download"), el("span", "sz", kb(f.bytes)));
      r.append(el("span", "fname", f.name), el("span", "fabout", f.about), used, dl); box.append(r);
    });
  }
  renderTop(); renderPills(); renderTasks(); renderFiles();
  var qi = document.getElementById("q");
  qi.addEventListener("input", function () { state.q = qi.value.trim().toLowerCase(); renderTasks(); });
  if (location.hash && document.getElementById(location.hash.slice(1)) == null && CAT[location.hash.slice(1, 2)]) { state.cat = "all"; renderPills(); renderTasks(); }
})();
</script>
</body>
</html>
'''
page = (PAGE.replace('__HOME__', HOME_NAV).replace('__COMPARE__', COMPARE_NAV).replace('__AINAV__', AI_NAV)
        .replace('__ICONS__', json.dumps(CAT_ICON))
        .replace('__DATA__', json.dumps(data, ensure_ascii=True).replace('<', '\\u003c')))
open(os.path.join(SITE, 'tasks.html'), 'w', encoding='utf-8').write(page)
print('tasks.html', round(len(page.encode()) / 1024), 'KB; files copied:', len(os.listdir(dst)))
