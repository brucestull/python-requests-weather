# get_forecast.py
from weather_options import fetch_forecast, get_unit, print_noon_forecast

unit = get_unit()
print_noon_forecast(fetch_forecast(), unit)
