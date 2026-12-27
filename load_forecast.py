# load_forecast.py
import json
from pathlib import Path


def latest_forecast_file():
    """Return the most recently saved forecast_*.json in this folder."""
    files = list(Path(".").glob("forecast_*.json"))
    if not files:
        raise SystemExit(
            "No saved forecast found. Run this first:\n"
            "    uv run get_forecast_out_json.py"
        )
    return max(files, key=lambda path: path.stat().st_mtime)


def load_forecast(filename):
    with open(filename, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data
