I'll start by looking at the attached file and loading the chart design guidance.

I built the page as one HTML file: [no_show_by_clinic.html](qw-file://workspace/artifacts/.versions/no_show_by_clinic_001.html). It shows a horizontal bar chart of no-show rate by clinic, and a dropdown filters it by insurance type (All, Commercial, Medicaid or Self-pay).

**Duplicates:** I found and removed 5 rows that were exact copies of other rows (visits V10047, V10056, V10182, V10220 and V10598). That took the file from 605 rows to 600 visits, with 73 no-shows. After that, no visit ID appears twice.

**How it works:**
- Bars are sorted from highest to lowest rate. The top clinic is shown in a highlight color and the rest in grey.
- Each bar is labelled with its rate and its count, for example "18.5% (24/130)".
- A dashed line marks the rate across all clinics for the selected insurance type.
- The headline updates with the filter.
- When a clinic has fewer than 20 visits in the current filter, a note appears saying its rate is a rough figure.

**What the data shows (all insurance types):**

| Clinic | No-show rate | No-shows / visits |
|---|---|---|
| Neurology | 18.5% | 24 / 130 |
| Cardiology | 13.1% | 13 / 99 |
| Endocrinology | 11.7% | 13 / 111 |
| Pulmonary | 9.2% | 13 / 141 |
| Gastroenterology | 8.4% | 10 / 119 |
| **All clinics** | **12.2%** | **73 / 600** |

Self-pay covers only 43 visits, split 5 to 14 per clinic, so when you filter to Self-pay the rates swing a lot. The small-sample note will appear for every clinic.

**Using the file:** Highcharts loads from a public CDN (jsDelivr), so the file needs internet access the first time it opens. The visit counts for each clinic and insurance type are built into the file, so it doesn't need the CSV and works when opened straight from your computer.

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>No-show rate by clinic</title>
<script src="https://cdn.jsdelivr.net/npm/highcharts@12.1.2/highcharts.js"></script>
<script src="https://cdn.jsdelivr.net/npm/highcharts@12.1.2/modules/accessibility.js"></script>
<style>
  :root {
    --color-bg: #faf9fc;
    --color-bg-secondary: #ffffff;
    --color-text: #1a1a1a;
    --color-text-secondary: #5e5e5e;
    --color-text-muted: #9ca3af;
    --color-border: rgba(0, 0, 0, 0.12);
    --color-border-light: rgba(0, 0, 0, 0.06);
    --color-border-strong: #d1d5db;
    --color-surface: #f9fafb;
    --color-surface-hover: #f3f4f6;
    --color-primary: #9333ea;
    --color-warning-bg: rgba(245, 158, 11, 0.1);
    --color-warning-text: #92400e;
    --font-sans: 'Helvetica Neue', 'Segoe UI', Helvetica, Arial, sans-serif;
    --font-mono: 'SF Mono', Menlo, Consolas, monospace;
    --radius-sm: 6px;
    --radius-md: 10px;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0;
    padding: 24px;
    background: var(--color-bg);
    color: var(--color-text);
    font-family: var(--font-sans);
    line-height: 1.5;
  }
  .wrap { max-width: 880px; margin: 0 auto; }
  header {
    display: flex;
    flex-wrap: wrap;
    align-items: flex-end;
    justify-content: space-between;
    gap: 16px;
    margin-bottom: 16px;
  }
  header > div { min-width: 0; }
  h1 { font-size: clamp(18px, 3vw, 22px); font-weight: 600; margin: 0 0 4px; }
  .sub { color: var(--color-text-secondary); font-size: 13px; margin: 0; }
  label { display: block; font-size: 12px; color: var(--color-text-muted); margin-bottom: 4px; }
  select {
    font: inherit;
    font-size: 14px;
    color: var(--color-text);
    background: var(--color-bg-secondary);
    border: 1px solid var(--color-border-strong);
    border-radius: var(--radius-sm);
    padding: 6px 28px 6px 10px;
    cursor: pointer;
    min-width: 180px;
  }
  select:hover { background: var(--color-surface-hover); }
  select:focus-visible { outline: 2px solid var(--color-primary); outline-offset: 1px; }
  .card {
    background: var(--color-bg-secondary);
    border: 1px solid var(--color-border-light);
    border-radius: var(--radius-md);
    padding: 16px 12px 8px;
  }
  #chart { height: 380px; }
  .note {
    display: none;
    margin: 12px 0 0;
    padding: 8px 12px;
    font-size: 13px;
    border-radius: var(--radius-sm);
    background: var(--color-warning-bg);
    color: var(--color-warning-text);
  }
  .source { font-size: 12px; color: var(--color-text-muted); margin: 12px 0 0; }
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div>
      <h1 id="headline">No-show rate by clinic</h1>
      <p class="sub" id="subhead">Share of scheduled visits where the patient did not show</p>
    </div>
    <div>
      <label for="insurance">Insurance type</label>
      <select id="insurance">
        <option value="All">All insurance types</option>
        <option value="Commercial">Commercial</option>
        <option value="Medicaid">Medicaid</option>
        <option value="Self-pay">Self-pay</option>
      </select>
    </div>
  </header>

  <div class="card">
    <div id="chart"></div>
  </div>
  <p class="note" id="note"></p>
  <p class="source">Source: clinic_visits.csv, 605 rows; 5 exact duplicate rows removed, leaving 600 visits (73 no-shows). Dashed line is the rate across all clinics for the selected insurance type.</p>
</div>

<script>
// Counts per clinic x insurance, computed from clinic_visits.csv after removing exact duplicate rows.
const DATA = [
  { clinic: "Cardiology",       insurance: "Commercial", visits: 48, no_shows: 3 },
  { clinic: "Cardiology",       insurance: "Medicaid",   visits: 46, no_shows: 10 },
  { clinic: "Cardiology",       insurance: "Self-pay",   visits: 5,  no_shows: 0 },
  { clinic: "Endocrinology",    insurance: "Commercial", visits: 53, no_shows: 2 },
  { clinic: "Endocrinology",    insurance: "Medicaid",   visits: 50, no_shows: 8 },
  { clinic: "Endocrinology",    insurance: "Self-pay",   visits: 8,  no_shows: 3 },
  { clinic: "Gastroenterology", insurance: "Commercial", visits: 58, no_shows: 3 },
  { clinic: "Gastroenterology", insurance: "Medicaid",   visits: 55, no_shows: 6 },
  { clinic: "Gastroenterology", insurance: "Self-pay",   visits: 6,  no_shows: 1 },
  { clinic: "Neurology",        insurance: "Commercial", visits: 67, no_shows: 11 },
  { clinic: "Neurology",        insurance: "Medicaid",   visits: 54, no_shows: 12 },
  { clinic: "Neurology",        insurance: "Self-pay",   visits: 9,  no_shows: 1 },
  { clinic: "Pulmonary",        insurance: "Commercial", visits: 75, no_shows: 3 },
  { clinic: "Pulmonary",        insurance: "Medicaid",   visits: 52, no_shows: 7 },
  { clinic: "Pulmonary",        insurance: "Self-pay",   visits: 14, no_shows: 3 }
];
const SMALL_N = 20;

const css = getComputedStyle(document.documentElement);
const get = (v) => css.getPropertyValue(v).trim();
const C = {
  text: get('--color-text'),
  text2: get('--color-text-secondary'),
  muted: get('--color-text-muted'),
  grid: get('--color-border-light'),
  border: get('--color-border'),
  grey: get('--color-border-strong'),
  primary: get('--color-primary'),
  surface: get('--color-surface'),
  font: get('--font-sans')
};

function summarize(ins) {
  const rows = ins === 'All' ? DATA : DATA.filter(r => r.insurance === ins);
  const byClinic = {};
  rows.forEach(r => {
    const c = byClinic[r.clinic] || (byClinic[r.clinic] = { visits: 0, no_shows: 0 });
    c.visits += r.visits;
    c.no_shows += r.no_shows;
  });
  const clinics = Object.keys(byClinic).map(name => ({
    name,
    visits: byClinic[name].visits,
    no_shows: byClinic[name].no_shows,
    rate: byClinic[name].visits ? 100 * byClinic[name].no_shows / byClinic[name].visits : 0
  })).sort((a, b) => b.rate - a.rate);
  const totV = clinics.reduce((s, c) => s + c.visits, 0);
  const totN = clinics.reduce((s, c) => s + c.no_shows, 0);
  return { clinics, overall: totV ? 100 * totN / totV : 0, totV, totN };
}

const chart = Highcharts.chart('chart', {
  chart: { type: 'bar', backgroundColor: 'transparent', style: { fontFamily: C.font } },
  title: { text: null },
  credits: { enabled: false },
  legend: { enabled: false },
  xAxis: {
    type: 'category',
    lineColor: C.border,
    tickLength: 0,
    labels: { style: { color: C.text, fontSize: '13px' } }
  },
  yAxis: {
    min: 0,
    title: { text: 'No-show rate (%)', style: { color: C.muted } },
    labels: { format: '{value}%', style: { color: C.text2 } },
    gridLineColor: C.grid
  },
  tooltip: {
    backgroundColor: C.surface,
    borderColor: C.border,
    style: { color: C.text },
    useHTML: true,
    formatter: function () {
      const p = this.point;
      return '<b>' + p.name + '</b><br>No-show rate: <b>' + p.y.toFixed(1) + '%</b><br>' +
        p.no_shows + ' no-shows of ' + p.visits + ' visits';
    }
  },
  plotOptions: {
    bar: {
      borderRadius: 3,
      borderWidth: 0,
      pointPadding: 0.12,
      groupPadding: 0.08,
      dataLabels: {
        enabled: true,
        useHTML: false,
        style: { color: C.text, fontWeight: '600', textOutline: 'none', fontSize: '12px' },
        formatter: function () {
          return this.point.y.toFixed(1) + '%  (' + this.point.no_shows + '/' + this.point.visits + ')';
        }
      }
    },
    series: { animation: { duration: 400 } }
  },
  series: [{ name: 'No-show rate', data: [] }]
});

function render(ins) {
  const s = summarize(ins);
  const top = s.clinics[0];
  const data = s.clinics.map((c, i) => ({
    name: c.name, y: Math.round(c.rate * 10) / 10,
    visits: c.visits, no_shows: c.no_shows,
    color: i === 0 ? C.primary : C.grey
  }));

  chart.yAxis[0].removePlotLine('overall');
  chart.yAxis[0].addPlotLine({
    id: 'overall', value: s.overall, color: C.text2, width: 1.5, dashStyle: 'Dash', zIndex: 5,
    label: {
      text: 'All clinics ' + s.overall.toFixed(1) + '%',
      rotation: 0, align: 'left', x: 4, y: -6, verticalAlign: 'top',
      style: { color: C.text2, fontSize: '11px' }
    }
  });
  chart.yAxis[0].setExtremes(0, Math.max(30, Math.ceil((top.rate + 6) / 5) * 5), false);
  chart.series[0].setData(data, true, true, false);

  const label = ins === 'All' ? 'all insurance types' : ins + ' patients';
  document.getElementById('headline').textContent =
    top.name + ' has the highest no-show rate for ' + label + ': ' + top.rate.toFixed(1) + '%';
  document.getElementById('subhead').textContent =
    s.totN + ' no-shows across ' + s.totV + ' visits (' + s.overall.toFixed(1) + '% overall). Bars sorted highest to lowest.';

  const small = s.clinics.filter(c => c.visits < SMALL_N);
  const note = document.getElementById('note');
  if (small.length) {
    note.style.display = 'block';
    note.textContent = 'Small samples: ' + small.map(c => c.name + ' (n=' + c.visits + ')').join(', ') +
      '. One visit more or less moves these rates by several points, so read them as rough.';
  } else {
    note.style.display = 'none';
  }
}

const select = document.getElementById('insurance');
select.addEventListener('change', () => render(select.value));
render('All');
</script>
</body>
</html>
```