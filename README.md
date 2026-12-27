# Python `requests` to Get Weather Forecast

Small Python scripts that use `requests` to get the next 5 days of weather from the [OpenWeatherMap 5-day / 3-hour forecast API](https://openweathermap.org/forecast5). Dependencies are managed with [uv](https://docs.astral.sh/uv/).

The commands below are for Bash (Linux, macOS or WSL).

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
git clone https://github.com/brucestull/python-requests-weather.git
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

This asks for the key without showing it on screen, then writes a new `.env` file. It replaces any `.env` already there. Git ignores `.env`, so the key is never committed.

```bash
read -rsp "Paste your OpenWeatherMap API key, then press Enter: " KEY && printf 'OPEN_WEATHER_API_KEY=%s\n' "$KEY" > .env && unset KEY && echo && echo "Saved .env"
```

## Get the weather

Run these from the repo folder.

### Print the forecast

```bash
uv run get_forecast.py
```

> **Note:** this script also prints the request URL, which contains your API key. Remove that line before sharing the output.

Example output, after the URL line:

```text
Weather forecast for Columbus,US (next 5 days):

2025-06-23: 26.5°C, broken clouds
2025-06-24: 28.1°C, light rain
2025-06-25: 29.0°C, clear sky
2025-06-26: 27.6°C, scattered clouds
2025-06-27: 25.8°C, moderate rain
```

Each line is the 12:00 UTC forecast for that day.

### Print the forecast and save it as JSON

```bash
uv run get_forecast_out_json.py
```

This saves the full forecast to a file named like `forecast_columbus_us_20250624_154343.json`. It does not print your API key.

### Use a different city

The default is `Columbus,US`. Set `CITY` as `City,CountryCode` for one run:

```bash
CITY="London,GB" uv run get_forecast.py
```

To change it for every run, add a line such as `CITY=London,GB` to `.env`.

### Make a daily summary (Markdown and HTML)

`main.py` averages each day's temperatures from a saved JSON file. It doesn't download anything, and it always reads `forecast_columbus_us_20250624_154343.json`, which is not in the repo. So save a new forecast first:

```bash
uv run get_forecast_out_json.py
```

Copy the newest saved forecast to the name `main.py` expects:

```bash
cp "$(ls -t forecast_*.json | head -n 1)" forecast_columbus_us_20250624_154343.json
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
| `city not found` | Check the spelling and use the `City,CountryCode` format. |
| `FileNotFoundError: ... forecast_columbus_us_20250624_154343.json` | Run the first two commands under "Make a daily summary" before `main.py`. |

## Files

| File | What it does |
| --- | --- |
| `get_forecast.py` | Downloads and prints the forecast. |
| `get_forecast_out_json.py` | Same, and saves the full JSON. |
| `main.py` | Summarizes a saved JSON file; exports Markdown and HTML. |
| `main_01.py`, `main_02_with_icons.py` | Earlier versions of `main.py`; they only print. |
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
