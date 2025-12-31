import json
from pathlib import Path
from datetime import datetime, timedelta

CACHE_DIR = Path.home() / ".weather-cli"
CACHE_FILE = CACHE_DIR / "cache.json"

def load_cache(city: str, cache_file: Path = CACHE_FILE):
    if not CACHE_FILE.exists():
        print('cache file does not exist')
        return None
    try:
        with open(CACHE_FILE, "r", encoding="utf-8") as f:
            cache = json.load(f)
        if cache["city"].lower() != city.lower():
            return None
        timestamp = datetime.fromisoformat(cache["timestamp"])
        if datetime.now() - timestamp < timedelta(minutes=15):
            return cache["data"]   # Возвращаем свежие данные
        print("The cache expired in 15 minutes.")
        return None
        
    except (json.JSONDecodeError, KeyError):
        return None

def save_cache(city: str, data: dict, cache_file: Path = CACHE_FILE):
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    cache = {
        "city":city,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "data": data
    }
    with open(CACHE_FILE, "w", encoding="utf-8") as f:
        json.dump(cache, f, indent=2, ensure_ascii=False)
