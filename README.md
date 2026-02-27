# 🌤️ SkyWatch — Weather Dashboard

A minimal Python weather dashboard using the **Open-Meteo** free, open-source weather API. No API key required.

## Features

- 🌡️ Current temperature, feels-like, and weather condition
- 💨 Wind speed & direction, humidity, pressure, UV index
- 🕐 24-hour hourly forecast with rain probability
- 📅 7-day daily outlook (high/low temps, rain chances)
- 🔍 Search any city worldwide
- ✨ Sleek dark UI — runs entirely in your browser

## Requirements

- Python 3.6+ (uses only standard library)
- An internet connection (fetches live data from open-meteo.com)

## Run

```bash
python weather_app.py
```

Then open your browser at: **http://localhost:8080**

## How It Works

1. The Python script starts a lightweight HTTP server on port 8080
2. It serves a single HTML page with embedded JavaScript
3. The browser directly queries:
   - `geocoding-api.open-meteo.com` — to convert city names to coordinates
   - `api.open-meteo.com` — to fetch live weather data
4. No backend weather fetching needed — everything runs client-side after the page loads

## APIs Used

| API | Purpose | Cost |
|-----|---------|------|
| [Open-Meteo Forecast](https://open-meteo.com/en/docs) | Weather data | Free |
| [Open-Meteo Geocoding](https://open-meteo.com/en/docs/geocoding-api) | City search | Free |

No API key or account required.
