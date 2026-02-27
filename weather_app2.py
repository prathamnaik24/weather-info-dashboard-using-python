
from http.server import HTTPServer, BaseHTTPRequestHandler

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>SkyWatch Weather Dashboard</title>
<link href="https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=DM+Mono:wght@300;400;500&display=swap" rel="stylesheet">
<style>
  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

  /* ── DEFAULT THEME ── */
  :root {
    --card:       rgba(255,255,255,0.12);
    --border:     rgba(255,255,255,0.15);
    --accent:     rgba(255,255,255,0.8);
    --text:       rgba(255,255,255,0.95);
    --text-muted: rgba(255,255,255,0.5);
    --text-deep:  rgba(255,255,255,0.7);
    --shadow:     rgba(0,0,0,0.2);
    --btn-text:   rgba(0,0,0,0.7);
  }

  /* ── BASE ── */
  body {
    background: linear-gradient(160deg, #1a1a2e 0%, #16213e 100%);
    min-height: 100vh;
    color: var(--text);
    font-family: 'DM Mono', monospace;
    overflow-x: hidden;
    transition: background 1.2s cubic-bezier(0.4,0,0.2,1), color 0.5s ease;
  }

  .container { max-width: 1100px; margin: 0 auto; padding: 2rem 1.5rem; }

  header {
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    margin-bottom: 2.5rem;
    padding-bottom: 1.5rem;
    border-bottom: 1px solid var(--border);
    transition: border-color 0.5s;
  }

  .brand {
    font-family: 'DM Serif Display', serif;
    font-size: 2.2rem;
    letter-spacing: -0.02em;
    line-height: 1;
    color: var(--text);
    transition: color 0.5s;
  }
  .brand span { color: var(--accent); font-style: italic; }

  .meta { text-align: right; }
  .meta .location { font-size: 0.9rem; color: var(--accent); letter-spacing: 0.05em; text-transform: uppercase; transition: color 0.5s; }
  .meta .timestamp { font-size: 0.7rem; color: var(--text-muted); margin-top: 0.25rem; transition: color 0.5s; }

  /* Theme badge */
  .theme-badge {
    display: inline-block;
    font-size: 0.65rem;
    padding: 0.25rem 0.75rem;
    border-radius: 20px;
    background: var(--card);
    border: 1px solid var(--border);
    color: var(--text-muted);
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 1rem;
    backdrop-filter: blur(8px);
    transition: all 0.5s;
  }

  /* Search */
  .search-bar { display: flex; gap: 0.75rem; margin-bottom: 1rem; }
  .search-bar input {
    flex: 1;
    background: var(--card);
    border: 1px solid var(--border);
    color: var(--text);
    font-family: 'DM Mono', monospace;
    font-size: 0.85rem;
    padding: 0.75rem 1rem;
    border-radius: 6px;
    outline: none;
    backdrop-filter: blur(8px);
    transition: border-color 0.3s, background 0.5s, color 0.5s;
  }
  .search-bar input:focus { border-color: var(--accent); }
  .search-bar input::placeholder { color: var(--text-muted); }
  .search-bar button {
    background: var(--accent);
    color: var(--btn-text);
    border: none;
    padding: 0.75rem 1.5rem;
    font-family: 'DM Mono', monospace;
    font-size: 0.85rem;
    font-weight: 500;
    border-radius: 6px;
    cursor: pointer;
    transition: opacity 0.2s, transform 0.1s, background 0.5s, color 0.5s;
    letter-spacing: 0.03em;
  }
  .search-bar button:hover { opacity: 0.85; }
  .search-bar button:active { transform: scale(0.98); }

  /* Hero */
  .hero {
    background: var(--card);
    backdrop-filter: blur(12px);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 2rem;
    margin-bottom: 1.5rem;
    display: grid;
    grid-template-columns: 1fr auto;
    gap: 2rem;
    align-items: center;
    box-shadow: 0 8px 32px var(--shadow);
    animation: fadeIn 0.6s ease;
    transition: background 0.5s, border-color 0.5s, box-shadow 0.5s;
  }
  .hero-temp { font-family: 'DM Serif Display', serif; font-size: 5rem; line-height: 1; letter-spacing: -0.03em; color: var(--text); transition: color 0.5s; }
  .hero-temp sup { font-size: 2rem; color: var(--accent); vertical-align: super; transition: color 0.5s; }
  .hero-desc { font-size: 1rem; color: var(--accent); margin-top: 0.5rem; letter-spacing: 0.05em; text-transform: uppercase; transition: color 0.5s; }
  .hero-feels { font-size: 0.75rem; color: var(--text-muted); margin-top: 0.25rem; transition: color 0.5s; }
  .hero-icon { font-size: 6rem; text-align: center; }

  /* Stats */
  .stats-grid { display: grid; grid-template-columns: repeat(4,1fr); gap: 1rem; margin-bottom: 1.5rem; }
  @media (max-width: 700px) { .stats-grid { grid-template-columns: repeat(2,1fr); } }

  .stat-card {
    background: var(--card);
    backdrop-filter: blur(8px);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1.25rem;
    box-shadow: 0 4px 16px var(--shadow);
    animation: fadeIn 0.6s ease;
    transition: border-color 0.3s, transform 0.2s, background 0.5s, box-shadow 0.5s;
  }
  .stat-card:hover { border-color: var(--accent); transform: translateY(-2px); }
  .stat-label { font-size: 0.65rem; color: var(--text-muted); text-transform: uppercase; letter-spacing: 0.1em; margin-bottom: 0.5rem; transition: color 0.5s; }
  .stat-value { font-size: 1.5rem; font-weight: 500; color: var(--text); transition: color 0.5s; }
  .stat-unit { font-size: 0.7rem; color: var(--text-muted); margin-left: 0.2rem; }
  .stat-icon { font-size: 1.2rem; float: right; margin-top: -0.2rem; }

  .section-title {
    font-size: 0.7rem; color: var(--text-muted); text-transform: uppercase;
    letter-spacing: 0.15em; margin-bottom: 1rem;
    border-left: 2px solid var(--accent); padding-left: 0.75rem;
    transition: color 0.5s, border-color 0.5s;
  }

  /* Hourly */
  .hourly-scroll { display: flex; gap: 0.75rem; overflow-x: auto; padding-bottom: 0.5rem; margin-bottom: 1.5rem; scrollbar-width: thin; scrollbar-color: var(--border) transparent; }
  .hour-card {
    flex: 0 0 80px;
    background: var(--card);
    backdrop-filter: blur(8px);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 0.85rem 0.5rem;
    text-align: center;
    box-shadow: 0 2px 8px var(--shadow);
    animation: fadeIn 0.5s ease;
    transition: border-color 0.3s, transform 0.2s, background 0.5s;
  }
  .hour-card:hover { border-color: var(--accent); transform: translateY(-3px); }
  .hour-card.now { border-color: var(--accent); }
  .hour-time { font-size: 0.65rem; color: var(--text-muted); margin-bottom: 0.4rem; }
  .hour-icon { font-size: 1.5rem; margin-bottom: 0.4rem; }
  .hour-temp { font-size: 0.9rem; color: var(--text); font-weight: 500; }
  .hour-rain { font-size: 0.6rem; color: var(--text-deep); margin-top: 0.2rem; }

  /* 7-day */
  .forecast-grid { display: grid; grid-template-columns: repeat(7,1fr); gap: 0.75rem; margin-bottom: 2rem; }
  @media (max-width: 700px) { .forecast-grid { grid-template-columns: repeat(4,1fr); } }

  .day-card {
    background: var(--card);
    backdrop-filter: blur(8px);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 1rem 0.5rem;
    text-align: center;
    box-shadow: 0 2px 8px var(--shadow);
    animation: fadeIn 0.6s ease;
    transition: border-color 0.3s, transform 0.2s, background 0.5s;
  }
  .day-card:hover { border-color: var(--accent); transform: translateY(-2px); }
  .day-name { font-size: 0.65rem; color: var(--text-muted); text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 0.5rem; }
  .day-icon { font-size: 1.8rem; margin-bottom: 0.5rem; }
  .day-high { font-size: 0.9rem; color: var(--text); font-weight: 500; }
  .day-low  { font-size: 0.75rem; color: var(--text-deep); margin-top: 0.1rem; }
  .day-rain { font-size: 0.6rem; color: var(--text-deep); margin-top: 0.3rem; }

  .error-msg { background: rgba(220,50,50,0.15); border: 1px solid rgba(220,50,50,0.3); color: #c0392b; border-radius: 10px; padding: 1.5rem; font-size: 0.85rem; margin: 1rem 0; }

  footer {
    text-align: center; font-size: 0.65rem; color: var(--text-muted);
    padding-top: 2rem; border-top: 1px solid var(--border);
    letter-spacing: 0.05em; transition: color 0.5s, border-color 0.5s;
  }
  footer a { color: var(--accent); text-decoration: none; }

  @keyframes fadeIn { from { opacity:0; transform:translateY(12px); } to { opacity:1; transform:translateY(0); } }
</style>
</head>
<body>
<div class="container">
  <header>
    <div class="brand">sky<span>watch</span></div>
    <div class="meta">
      <div class="location" id="locationLabel">Loading...</div>
      <div class="timestamp" id="timestampLabel"></div>
    </div>
  </header>

  <div class="search-bar">
    <input type="text" id="cityInput" placeholder="Enter city name (e.g. Mumbai, Tokyo, Paris)..." />
    <button onclick="fetchWeather()">Search</button>
  </div>

  <div id="themeBadge" class="theme-badge">⏳ Detecting weather theme...</div>

  <div id="weatherContent"></div>

  <footer>
    Powered by <a href="https://open-meteo.com" target="_blank">Open-Meteo API</a> &mdash; Free &amp; Open Source Weather
  </footer>
</div>

<script>
const WMO_CODES = {
  0:  ['Clear Sky',               '☀️'],
  1:  ['Mainly Clear',            '🌤️'],
  2:  ['Partly Cloudy',           '⛅'],
  3:  ['Overcast',                '☁️'],
  45: ['Foggy',                   '🌫️'],
  48: ['Icy Fog',                 '🌫️'],
  51: ['Light Drizzle',           '🌦️'],
  53: ['Drizzle',                 '🌦️'],
  55: ['Heavy Drizzle',           '🌧️'],
  61: ['Light Rain',              '🌧️'],
  63: ['Rain',                    '🌧️'],
  65: ['Heavy Rain',              '🌧️'],
  71: ['Light Snow',              '🌨️'],
  73: ['Snow',                    '❄️'],
  75: ['Heavy Snow',              '❄️'],
  77: ['Snow Grains',             '🌨️'],
  80: ['Light Showers',           '🌦️'],
  81: ['Showers',                 '🌧️'],
  82: ['Heavy Showers',           '⛈️'],
  85: ['Snow Showers',            '🌨️'],
  86: ['Heavy Snow Showers',      '❄️'],
  95: ['Thunderstorm',            '⛈️'],
  96: ['Thunderstorm + Hail',     '⛈️'],
  99: ['Thunderstorm + Heavy Hail','⛈️']
};

const DAYS  = ['Sun','Mon','Tue','Wed','Thu','Fri','Sat'];
const HOURS = Array.from({length:24}, (_,i) =>
  i < 12 ? (i===0?'12':i)+' AM' : (i===12?'12':i-12)+' PM'
);

function getDesc(code) { return WMO_CODES[code] || ['Unknown','🌡️']; }

function windDir(deg) {
  const dirs = ['N','NE','E','SE','S','SW','W','NW'];
  return dirs[Math.round(deg / 45) % 8];
}

/* ── TEMPERATURE → BACKGROUND COLOR ──
   ≤  0°C  light blue  (extreme cold)
    10°C   steel blue
    20°C   cool grey-blue
    28°C   warm amber
    35°C   orange
   ≥ 42°C  deep orange (extreme heat)
   Colors interpolated smoothly between stops.
*/
const TEMP_STOPS = [
  { t: -10, bg1: '#a8d8f0', bg2: '#7bbfdc' },
  { t:   0, bg1: '#a8d8f0', bg2: '#7bbfdc' },
  { t:  10, bg1: '#7ec8e3', bg2: '#5aaccf' },
  { t:  20, bg1: '#b0c4de', bg2: '#8faec8' },
  { t:  28, bg1: '#ffe082', bg2: '#ffd54f' },
  { t:  35, bg1: '#ff8c42', bg2: '#f97316' },
  { t:  42, bg1: '#e64a19', bg2: '#bf360c' },
];

function lerpHex(c1, c2, t) {
  const h = s => parseInt(s, 16);
  const r1=h(c1.slice(1,3)),g1=h(c1.slice(3,5)),b1=h(c1.slice(5,7));
  const r2=h(c2.slice(1,3)),g2=h(c2.slice(3,5)),b2=h(c2.slice(5,7));
  return `rgb(${Math.round(r1+(r2-r1)*t)},${Math.round(g1+(g2-g1)*t)},${Math.round(b1+(b2-b1)*t)})`;
}

function tempToBackground(temp) {
  const t = Math.max(-10, Math.min(42, temp));
  let lo = TEMP_STOPS[0], hi = TEMP_STOPS[TEMP_STOPS.length-1];
  for (let i = 0; i < TEMP_STOPS.length-1; i++) {
    if (t >= TEMP_STOPS[i].t && t <= TEMP_STOPS[i+1].t) {
      lo = TEMP_STOPS[i]; hi = TEMP_STOPS[i+1]; break;
    }
  }
  const frac = (hi.t === lo.t) ? 0 : (t - lo.t) / (hi.t - lo.t);
  return {
    bg1: lerpHex(lo.bg1, hi.bg1, frac),
    bg2: lerpHex(lo.bg2, hi.bg2, frac)
  };
}

function tempLabel(temp) {
  if (temp <= 0)  return '🧊 Extreme Cold';
  if (temp <= 10) return '❄️ Very Cold';
  if (temp <= 18) return '🌬️ Cold';
  if (temp <= 24) return '🌤️ Mild';
  if (temp <= 30) return '🌞 Warm';
  if (temp <= 36) return '🔆 Hot';
  if (temp <= 40) return '🌡️ Very Hot';
  return '🔥 Extreme Heat';
}

function applyTheme(code, temp) {
  const { bg1, bg2 } = tempToBackground(temp);
  document.body.style.background = `linear-gradient(160deg, ${bg1} 0%, ${bg2} 100%)`;
  document.getElementById('themeBadge').textContent = tempLabel(temp);
}

async function geocode(city) {
  const res  = await fetch(`https://geocoding-api.open-meteo.com/v1/search?name=${encodeURIComponent(city)}&count=1&language=en&format=json`);
  const data = await res.json();
  if (!data.results?.length) throw new Error('City not found. Try another name.');
  return data.results[0];
}

async function getWeather(lat, lon) {
  const res = await fetch(
    `https://api.open-meteo.com/v1/forecast?latitude=${lat}&longitude=${lon}` +
    `&current=temperature_2m,apparent_temperature,weather_code,wind_speed_10m,wind_direction_10m,relative_humidity_2m,surface_pressure,uv_index` +
    `&hourly=temperature_2m,weather_code,precipitation_probability` +
    `&daily=weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max` +
    `&timezone=auto&forecast_days=7`
  );
  return await res.json();
}

async function fetchWeather() {
  const city = document.getElementById('cityInput').value.trim();
  if (!city) return;
  document.getElementById('weatherContent').innerHTML =
    `<div style="text-align:center;padding:3rem;color:var(--text-muted);font-size:0.85rem;">Fetching weather data...</div>`;
  try {
    const geo  = await geocode(city);
    const data = await getWeather(geo.latitude, geo.longitude);
    renderDashboard(data, geo);
  } catch(e) {
    document.getElementById('weatherContent').innerHTML =
      `<div class="error-msg">&#9888;&#65039; ${e.message || 'Failed to fetch weather data.'}</div>`;
  }
}

function renderDashboard(data, geo) {
  const c    = data.current;
  const now  = new Date();
  const [desc, icon] = getDesc(c.weather_code);
  const temp = Math.round(c.temperature_2m);

  applyTheme(c.weather_code, temp);

  document.getElementById('locationLabel').textContent =
    `${geo.name}${geo.country_code ? ', '+geo.country_code : ''}`;
  document.getElementById('timestampLabel').textContent = now.toLocaleString();

  let html = `
    <div class="hero">
      <div>
        <div class="hero-temp">${temp}<sup>&deg;C</sup></div>
        <div class="hero-desc">${desc}</div>
        <div class="hero-feels">Feels like ${Math.round(c.apparent_temperature)}&deg;C &nbsp;&middot;&nbsp; ${geo.name}</div>
      </div>
      <div class="hero-icon">${icon}</div>
    </div>
    <div class="stats-grid">
      <div class="stat-card"><div class="stat-icon">&#128167;</div><div class="stat-label">Humidity</div><div class="stat-value">${c.relative_humidity_2m}<span class="stat-unit">%</span></div></div>
      <div class="stat-card"><div class="stat-icon">&#128168;</div><div class="stat-label">Wind</div><div class="stat-value">${Math.round(c.wind_speed_10m)}<span class="stat-unit">km/h ${windDir(c.wind_direction_10m)}</span></div></div>
      <div class="stat-card"><div class="stat-icon">&#128309;</div><div class="stat-label">Pressure</div><div class="stat-value">${Math.round(c.surface_pressure)}<span class="stat-unit">hPa</span></div></div>
      <div class="stat-card"><div class="stat-icon">&#127774;</div><div class="stat-label">UV Index</div><div class="stat-value">${c.uv_index ?? '&mdash;'}</div></div>
    </div>`;

  const hourNow = now.getHours();
  const hourly  = data.hourly;
  html += `<div class="section-title">24-Hour Forecast</div><div class="hourly-scroll">`;
  for (let i = 0; i < 24; i++) {
    const idx = hourNow + i;
    if (idx >= hourly.temperature_2m.length) break;
    const [, hIcon] = getDesc(hourly.weather_code[idx]);
    const rain = hourly.precipitation_probability[idx];
    html += `<div class="hour-card ${i===0?'now':''}">
      <div class="hour-time">${i===0?'NOW':HOURS[(hourNow+i)%24]}</div>
      <div class="hour-icon">${hIcon}</div>
      <div class="hour-temp">${Math.round(hourly.temperature_2m[idx])}&deg;</div>
      ${rain>20?`<div class="hour-rain">&#128167;${rain}%</div>`:''}
    </div>`;
  }
  html += `</div>`;

  const daily = data.daily;
  html += `<div class="section-title">7-Day Outlook</div><div class="forecast-grid">`;
  for (let i = 0; i < 7; i++) {
    const d = new Date(daily.time[i]);
    const [, dIcon] = getDesc(daily.weather_code[i]);
    html += `<div class="day-card">
      <div class="day-name">${i===0?'Today':DAYS[d.getDay()]}</div>
      <div class="day-icon">${dIcon}</div>
      <div class="day-high">${Math.round(daily.temperature_2m_max[i])}&deg;</div>
      <div class="day-low">${Math.round(daily.temperature_2m_min[i])}&deg;</div>
      ${daily.precipitation_probability_max[i]>20?`<div class="day-rain">&#128167;${daily.precipitation_probability_max[i]}%</div>`:''}
    </div>`;
  }
  html += `</div>`;

  document.getElementById('weatherContent').innerHTML = html;
}

window.onload = () => {
  document.getElementById('cityInput').value = 'Mumbai';
  document.getElementById('timestampLabel').textContent = new Date().toLocaleString();
  document.getElementById('cityInput').addEventListener('keydown', e => {
    if (e.key === 'Enter') fetchWeather();
  });
  fetchWeather();
};
</script>
</body>
</html>
"""

class WeatherHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(HTML_TEMPLATE.encode('utf-8'))

    def log_message(self, format, *args):
        print(f"  [{self.address_string()}] {format % args}")

if __name__ == '__main__':
    PORT = 8080
    server = HTTPServer(('', PORT), WeatherHandler)
    print(f"""
╔═══════════════════════════════════════╗
║       SkyWatch Weather Dashboard      ║
╠═══════════════════════════════════════╣
║  Server running at:                   ║
║  → http://localhost:{PORT}              ║
║                                       ║
║  Press Ctrl+C to stop                 ║
╚═══════════════════════════════════════╝
    """)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n  Server stopped.")
