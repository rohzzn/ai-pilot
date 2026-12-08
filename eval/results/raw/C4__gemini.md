Here is the complete, self-contained single-file HTML page. It uses pure HTML, CSS, and vanilla JavaScript (no external dependencies required) to render an interactive bar chart of the no-show rate by clinic with a dropdown to filter by insurance type.

Data Cleaning Summary (clinic_visits.csv)

Original rows: 605
Excluded rows (5 exact duplicates): V10598, V10220, V10056, V10047, and V10182 were removed because they were exact duplicate rows.
Final dataset: 600 unique visits across 5 clinics and 3 insurance types (Commercial: 301, Medicaid: 257, Self-pay: 42).

Complete HTML File (no_show_by_clinic.html)

<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Clinic No-Show Rate by Insurance Type</title>
  <style>
    :root {
      --bg: #f8fafc;
      --card: #ffffff;
      --text: #0f172a;
      --muted: #64748b;
      --border: #e2e8f0;
      --bar: #2563eb;
      --bar-hover: #1d4ed8;
      --grid: #e2e8f0;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      background-color: var(--bg);
      color: var(--text);
      padding: 32px 16px;
      line-height: 1.5;
    }

    .container {
      max-width: 880px;
      margin: 0 auto;
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 28px 32px;
      box-shadow: 0 4px 16px rgba(15, 23, 42, 0.05);
    }

    .header {
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: flex-start;
      gap: 16px;
      margin-bottom: 24px;
    }

    h1 {
      font-size: 1.45rem;
      font-weight: 700;
      color: var(--text);
    }

    .subtitle {
      font-size: 0.9rem;
      color: var(--muted);
      margin-top: 4px;
    }

    .control-group {
      display: flex;
      flex-direction: column;
      gap: 6px;
    }

    .control-group label {
      font-size: 0.8rem;
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      color: var(--muted);
    }

    select {
      padding: 8px 14px;
      font-size: 0.95rem;
      border: 1px solid var(--border);
      border-radius: 8px;
      background-color: #ffffff;
      color: var(--text);
      cursor: pointer;
      min-width: 190px;
      outline: none;
      transition: border-color 0.15s ease;
    }

    select:focus {
      border-color: var(--bar);
    }

    .kpi-row {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
      gap: 12px;
      margin-bottom: 24px;
    }

    .kpi-card {
      background: var(--bg);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 12px 16px;
    }

    .kpi-label {
      font-size: 0.78rem;
      color: var(--muted);
      text-transform: uppercase;
      letter-spacing: 0.04em;
    }

    .kpi-value {
      font-size: 1.35rem;
      font-weight: 700;
      color: var(--text);
      margin-top: 2px;
    }

    .chart-wrapper {
      position: relative;
      width: 100%;
    }

    svg {
      width: 100%;
      height: auto;
      display: block;
    }

    .bar {
      fill: var(--bar);
      transition: fill 0.15s ease;
      cursor: pointer;
    }

    .bar:hover {
      fill: var(--bar-hover);
    }

    .tooltip {
      position: absolute;
      pointer-events: none;
      background: #0f172a;
      color: #ffffff;
      padding: 8px 12px;
      border-radius: 6px;
      font-size: 0.85rem;
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
      opacity: 0;
      transition: opacity 0.12s ease;
      white-space: nowrap;
      z-index: 10;
    }

    .footer {
      margin-top: 20px;
      padding-top: 14px;
      border-top: 1px solid var(--border);
      font-size: 0.82rem;
      color: var(--muted);
    }
  </style>
</head>
<body>
  <div class="container">
    <div class="header">
      <div>
        <h1>No-Show Rate by Clinic</h1>
        <p class="subtitle">Source: clinic_visits.csv (5 exact duplicate rows removed; 600 unique visits)</p>
      </div>
      <div class="control-group">
        <label for="insuranceFilter">Insurance Type</label>
        <select id="insuranceFilter">
          <option value="All">All Insurance Types</option>
          <option value="Commercial">Commercial</option>
          <option value="Medicaid">Medicaid</option>
          <option value="Self-pay">Self-pay</option>
        </select>
      </div>
    </div>

    <div class="kpi-row">
      <div class="kpi-card">
        <div class="kpi-label">Total Visits</div>
        <div class="kpi-value" id="kpiTotal">-</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">Total No-Shows</div>
        <div class="kpi-value" id="kpiNoShows">-</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">Overall No-Show Rate</div>
        <div class="kpi-value" id="kpiRate">-</div>
      </div>
    </div>

    <div class="chart-wrapper" id="chartWrapper">
      <svg id="barChart" viewBox="0 0 800 400" role="img" aria-label="Bar chart of no-show rate by clinic"></svg>
      <div class="tooltip" id="tooltip"></div>
    </div>

    <div class="footer">
      Exact duplicate visit records excluded prior to aggregation: V10598, V10220, V10056, V10047, V10182.
    </div>
  </div>

  <script>
    const DATA = {
      "All": [
        { clinic: "Cardiology", no_shows: 13, total: 99, rate: 13.13 },
        { clinic: "Endocrinology", no_shows: 13, total: 111, rate: 11.71 },
        { clinic: "Gastroenterology", no_shows: 10, total: 119, rate: 8.40 },
        { clinic: "Neurology", no_shows: 24, total: 130, rate: 18.46 },
        { clinic: "Pulmonary", no_shows: 13, total: 141, rate: 9.22 }
      ],
      "Commercial": [
        { clinic: "Cardiology", no_shows: 3, total: 48, rate: 6.25 },
        { clinic: "Endocrinology", no_shows: 2, total: 53, rate: 3.77 },
        { clinic: "Gastroenterology", no_shows: 3, total: 58, rate: 5.17 },
        { clinic: "Neurology", no_shows: 11, total: 67, rate: 16.42 },
        { clinic: "Pulmonary", no_shows: 3, total: 75, rate: 4.00 }
      ],
      "Medicaid": [
        { clinic: "Cardiology", no_shows: 10, total: 46, rate: 21.74 },
        { clinic: "Endocrinology", no_shows: 8, total: 50, rate: 16.00 },
        { clinic: "Gastroenterology", no_shows: 6, total: 55, rate: 10.91 },
        { clinic: "Neurology", no_shows: 12, total: 54, rate: 22.22 },
        { clinic: "Pulmonary", no_shows: 7, total: 52, rate: 13.46 }
      ],
      "Self-pay": [
        { clinic: "Cardiology", no_shows: 0, total: 5, rate: 0.00 },
        { clinic: "Endocrinology", no_shows: 3, total: 8, rate: 37.50 },
        { clinic: "Gastroenterology", no_shows: 1, total: 6, rate: 16.67 },
        { clinic: "Neurology", no_shows: 1, total: 9, rate: 11.11 },
        { clinic: "Pulmonary", no_shows: 3, total: 14, rate: 21.43 }
      ]
    };

    const svg = document.getElementById("barChart");
    const tooltip = document.getElementById("tooltip");
    const wrapper = document.getElementById("chartWrapper");
    const filterEl = document.getElementById("insuranceFilter");
    const kpiTotal = document.getElementById("kpiTotal");
    const kpiNoShows = document.getElementById("kpiNoShows");
    const kpiRate = document.getElementById("kpiRate");

    function createSvgEl(tag, attrs = {}) {
      const el = document.createElementNS("http://www.w3.org/2000/svg", tag);
      for (const [k, v] of Object.entries(attrs)) {
        el.setAttribute(k, v);
      }
      return el;
    }

    function renderChart(insuranceKey) {
      const rows = DATA[insuranceKey];
      const totalVisits = rows.reduce((sum, r) => sum + r.total, 0);
      const totalNoShows = rows.reduce((sum, r) => sum + r.no_shows, 0);
      const overallRate = totalVisits > 0 ? ((totalNoShows / totalVisits) * 100).toFixed(2) : "0.00";

      kpiTotal.textContent = totalVisits.toLocaleString();
      kpiNoShows.textContent = totalNoShows.toLocaleString();
      kpiRate.textContent = `${overallRate}%`;

      svg.innerHTML = "";

      const width = 800;
      const height = 400;
      const margin = { top: 32, right: 24, bottom: 56, left: 60 };
      const plotW = width - margin.left - margin.right;
      const plotH = height - margin.top - margin.bottom;

      const maxVal = Math.max(...rows.map(r => r.rate), 20);
      const yMax = Math.ceil(maxVal / 10) * 10;
      const tickCount = 5;

      // Y-axis gridlines and labels
      for (let i = 0; i <= tickCount; i++) {
        const val = (yMax / tickCount) * i;
        const y = margin.top + plotH - (val / yMax) * plotH;

        svg.appendChild(createSvgEl("line", {
          x1: margin.left,
          x2: width - margin.right,
          y1: y,
          y2: y,
          stroke: "#e2e8f0",
          "stroke-width": 1
        }));

        const label = createSvgEl("text", {
          x: margin.left - 10,
          y: y + 4,
          "text-anchor": "end",
          fill: "#64748b",
          "font-size": "12"
        });
        label.textContent = `${val.toFixed(0)}%`;
        svg.appendChild(label);
      }

      // Y-axis title
      const yTitle = createSvgEl("text", {
        x: -(margin.top + plotH / 2),
        y: 18,
        transform: "rotate(-90)",
        "text-anchor": "middle",
        fill: "#475569",
        "font-size": "12",
        "font-weight": "600"
      });
      yTitle.textContent = "No-Show Rate (%)";
      svg.appendChild(yTitle);

      // Bars and X-axis labels
      const slotW = plotW / rows.length;
      const barW = Math.min(72, slotW * 0.55);

      rows.forEach((d, idx) => {
        const xCenter = margin.left + slotW * idx + slotW / 2;
        const barH = (d.rate / yMax) * plotH;
        const x = xCenter - barW / 2;
        const y = margin.top + plotH - barH;

        const rect = createSvgEl("rect", {
          class: "bar",
          x,
          y,
          width: barW,
          height: Math.max(barH, 0),
          rx: 5
        });

        rect.addEventListener("mousemove", (e) => {
          const bounds = wrapper.getBoundingClientRect();
          tooltip.innerHTML = `<strong>${d.clinic}</strong><br/>No-Show Rate: ${d.rate.toFixed(2)}%<br/>No-Shows: ${d.no_shows} / ${d.total} visits`;
          tooltip.style.opacity = "1";
          tooltip.style.left = `${e.clientX - bounds.left + 12}px`;
          tooltip.style.top = `${e.clientY - bounds.top - 48}px`;
        });

        rect.addEventListener("mouseleave", () => {
          tooltip.style.opacity = "0";
        });

        svg.appendChild(rect);

        // Value label above bar
        const valLabel = createSvgEl("text", {
          x: xCenter,
          y: y - 8,
          "text-anchor": "middle",
          fill: "#0f172a",
          "font-size": "12",
          "font-weight": "600"
        });
        valLabel.textContent = `${d.rate.toFixed(1)}%`;
        svg.appendChild(valLabel);

        // X-axis clinic label
        const xLabel = createSvgEl("text", {
          x: xCenter,
          y: margin.top + plotH + 24,
          "text-anchor": "middle",
          fill: "#334155",
          "font-size": "13",
          "font-weight": "500"
        });
        xLabel.textContent = d.clinic;
        svg.appendChild(xLabel);
      });
    }

    filterEl.addEventListener("change", (e) => renderChart(e.target.value));
    renderChart("All");
  </script>
</body>
</html>

Would you like to add any additional filters (such as visit type or telehealth status) or sort the bars by no-show rate?