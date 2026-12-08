// Collect outbound links in the conversation area into a focused textarea (then real cmd+c copies them).
const main = document.querySelector('main') || document.body;
const own = /claude\.ai|copilot\.cloud\.microsoft|microsoft365\.com|office\.com|quicksight|chatgpt\.com|openai\.com|vertexaisearch|google\.com\/(?!url)|gstatic/;
const as = [...main.querySelectorAll('a[href^="http"]')].filter(a => !a.closest('nav') && !own.test(a.href));
const seen = new Set(), lines = [];
for (const a of as) { if (seen.has(a.href)) continue; seen.add(a.href);
  lines.push('- ' + ((a.innerText || a.getAttribute('aria-label') || a.title || '').trim().replace(/\s+/g, ' ').slice(0, 140)) + ' | ' + a.href); }
let ta = document.getElementById('__cc_out');
if (!ta) { ta = document.createElement('textarea'); ta.id = '__cc_out';
  Object.assign(ta.style, {position: 'fixed', left: '10px', bottom: '10px', width: '160px', height: '30px', zIndex: 2147483647}); document.body.appendChild(ta); }
ta.value = lines.join('\n'); ta.focus(); ta.select();
lines.length + ' links';
