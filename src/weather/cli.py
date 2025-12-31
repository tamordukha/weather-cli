import json
import pathlib as Path
import argparse

from datetime import datetime
from .cache import load_cache, save_cache
from .api import get_weather


def parse_args():
    parser = argparse.ArgumentParser(description="Weather CLI application")

    parser.add_argument("--city", required=True, help="find out weather data for a city")
    parser.add_argument("--verbose", action="store_true", help="Show full API response")

    return parser.parse_args()

def main():
    args = parse_args()
    city = args.city

    #Проверка кэша
    cached = load_cache(city)
    if cached:
        if args.verbose:
            print("Using cached data:")
            print(cached)
        else:
            current = cached["current_condition"][0]
            temp = {"C": current["temp_C"], "F": current["temp_F"]}
            condition = current["weatherDesc"][0]["value"]
            humidity = current["humidity"]
            print(f"{city} weather:")
            print(f"Temperature: {temp['C']}C / {temp['F']}F")
            print(f"Condition: {condition}")
            print(f"Humidity: {humidity}%")
        return
    
    #Сохраняет данные с API если города нет в кэше
    data = get_weather(city)
    if data:
        save_cache(city, data)
        if args.verbose:
            print("From API:")
            print(data)
        else:
            current = data["current_condition"][0]
            temp = {"C": current["temp_C"], "F": current["temp_F"]}
            condition = current["weatherDesc"][0]["value"]
            humidity = current["humidity"]
            print(f"{city} weather:")
            print(f"Temperature: {temp['C']}C / {temp['F']}F")
            print(f"Condition: {condition}")
            print(f"Humidity: {humidity}%")
        return
    else:
        print("Failed to get weather")

if __name__ == "__main__":
    main()
