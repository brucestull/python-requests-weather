# Python `requests` to Get Weather Forecast

Small Python scripts that use `requests` to get the next 5 days of weather from the [OpenWeatherMap 5-day / 3-hour forecast API](https://openweathermap.org/forecast5). Dependencies are managed with [uv](https://docs.astral.sh/uv/).

## Quick command

After the one-time setup below, this gets a fresh forecast and makes the daily summary:

```bash
cd ~/REPOSITORIES/python-requests-weather && uv run get_forecast_out_json.py && uv run main.py
```

The same in Fahrenheit:

```bash
cd ~/REPOSITORIES/python-requests-weather && uv run get_forecast_out_json.py --unit F && uv run main.py --unit F
```

These expect the repo in `~/REPOSITORIES`. All commands here are for Bash (Linux, macOS or WSL).

## Setup (one time)

### 1. Get an API key

Register for a free key at <https://openweathermap.org/api>. A new key can take a while to start working.

### 2. Install uv

Skip this if `uv --version` already works. Open a new terminal afterwards.

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 3. Clone the repo

```bash
mkdir -p ~/REPOSITORIES && cd ~/REPOSITORIES && git clone https://github.com/brucestull/python-requests-weather.git
```

```bash
cd python-requests-weather
```

### 4. Install the dependencies

uv creates `.venv` and installs the exact versions in `uv.lock`. It also downloads Python 3.12 if you don't have it.

```bash
uv sync
```

### 5. Save your API key in `.env`

This asks for the key without showing it on screen, then adds it to `.env`. Git ignores `.env`, so the key is never committed.

```bash
read -rsp "Paste your OpenWeatherMap API key, then press Enter: " KEY && printf '\nOPEN_WEATHER_API_KEY=%s\n' "$KEY" >> .env && unset KEY && echo && echo "Saved .env"
```

### 6. Save your location

The app uses your exact latitude and longitude, so there is no city to look up. To copy them from [Google Maps](https://www.google.com/maps):

- **Computer:** right-click your spot on the map, then click the two numbers at the top of the menu.
- **Phone:** press and hold your spot, then copy the two numbers.

Paste them when this asks:

```bash
read -rp "Paste your latitude, longitude, then press Enter: " LOC && printf '\nCOORDINATES="%s"\n' "$LOC" >> .env && unset LOC && echo "Saved location"
```

To move to a new location, run it again. The last one in `.env` is used. Your location stays in `.env`, which git ignores, and is sent only to OpenWeatherMap.

## Get the weather

Run these from the repo folder.

### Print the forecast

```bash
uv run get_forecast.py
```

Example output:

```text
Weather forecast for Columbus, US:

2025-06-23: 26.5°C, broken clouds
2025-06-24: 28.1°C, light rain
2025-06-25: 29.0°C, clear sky
2025-06-26: 27.6°C, scattered clouds
2025-06-27: 25.8°C, moderate rain
```

Each line is the 12:00 UTC forecast for that day. The place name is the one OpenWeatherMap gives for your coordinates.

### Print the forecast and save it as JSON

```bash
uv run get_forecast_out_json.py
```

This saves the full forecast to a file named like `forecast_columbus_us_20250624_154343.json`.

### Choose Celsius or Fahrenheit

Celsius is the default. Add `--unit F` for one run:

```bash
uv run get_forecast.py --unit F
```

Always use Fahrenheit:

```bash
printf '\nTEMP_UNIT=F\n' >> .env
```

Go back to Celsius:

```bash
printf '\nTEMP_UNIT=C\n' >> .env
```

`--unit` works with `get_forecast.py`, `get_forecast_out_json.py` and `main.py`, and wins over `TEMP_UNIT`. Saved JSON files are always in Celsius, so any saved forecast can be shown in either unit.

### Use a different location once

```bash
COORDINATES="51.5074, -0.1278" uv run get_forecast.py
```

### Make a daily summary (Markdown and HTML)

`main.py` averages each day's temperatures from a saved JSON file. It doesn't download anything; it uses the newest `forecast_*.json` in the folder. So save a new forecast first:

```bash
uv run get_forecast_out_json.py
```

Then make the summary:

```bash
uv run main.py
```

This prints the summary and writes `forecast_summary.md` and `forecast_summary.html`.

## Troubleshooting

| Message | Meaning |
| --- | --- |
| `Invalid API key` | The key in `.env` is missing or wrong, or it is new and not active yet. |
| `No location set` | Run the command in "Save your location". |
| `COORDINATES must ...` | Save your location again. Use decimal numbers, latitude first. |
| `No saved forecast found` | Run `uv run get_forecast_out_json.py` before `main.py`. |

## Files

| File | What it does |
| --- | --- |
| `get_forecast.py` | Downloads and prints the forecast. |
| `get_forecast_out_json.py` | Same, and saves the full JSON. |
| `main.py` | Summarizes the newest saved JSON file; exports Markdown and HTML. |
| `main_01.py`, `main_02_with_icons.py` | Earlier versions of `main.py`; they only print, always in Celsius. |
| `weather_options.py` | Location, temperature unit and download code shared by the scripts. |
| `load_forecast.py`, `process_*.py`, `export_*.py` | Helpers used by `main.py`. |

## Development

Format the code:

```bash
uv run isort --profile black . && uv run black .
```

Check the style:

```bash
uv run flake8 --exclude .venv
```

Update all dependencies to their newest versions:

```bash
uv lock --upgrade && uv sync
```

## Reference

- [Get 5-day Weather Forecast - ChatGPT - Private](https://chatgpt.com/c/68596128-1718-8002-bdc2-c5a42ae3d21a)
