# get_forecast_out_json.py
import json
import re
from datetime import datetime

from weather_options import fetch_forecast, get_unit, print_noon_forecast


# Slugify place name (e.g., Columbus,US -> columbus_us)
def slugify_city(city):
    return re.sub(r"[^a-z0-9]+", "_", city.lower())


# Generate timestamped filename
def forecast_filename(city):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"forecast_{slugify_city(city)}_{timestamp}.json"


unit = get_unit()
data = fetch_forecast()

# Save the full data to file (always in Celsius)
filename = forecast_filename(f"{data['city']['name']},{data['city']['country']}")
with open(filename, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)
print(f"\n✅ Full forecast data saved to '{filename}'\n")

print_noon_forecast(data, unit)
