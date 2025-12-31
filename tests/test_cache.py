import json
import tempfile
from pathlib import Path
from datetime import datetime, timedelta
import pytest
from weather.cache import load_cache, save_cache


@pytest.fixture

def temp_cache_file():
    with tempfile.TemporaryDirectory() as tmpdir:
        path = Path(tmpdir) / "cache.json"
        path.touch()
        yield path  # возвращаем путь для теста

def test_save_and_load_cache(temp_cache_file):
    city = "TestCity"
    data = {"temp": 25, "condition":"Sunny"}

    #Сохраняет данные в кэш
    save_cache(city, data, cache_file=temp_cache_file)

    # Загружаем сразу после сохранения — должны получить те же данные
    loaded = load_cache(city, cache_file=temp_cache_file)
    assert loaded == data

def test_load_cache_expired(temp_cache_file):
    city = "OldCity"
    data = {"temp": 25}
    old_timestamp = (datetime.now() - timedelta(minutes=20)).isoformat()
    cache = {
        "city": city,
        "timestamp": old_timestamp,
        "data": data
    }

    temp_cache_file.parent.mkdir(parents=True, exist_ok=True)
    with open(temp_cache_file, "w", encoding="utf-8") as f:
        json.dump(cache, f)

    loaded = load_cache(city, cache_file=temp_cache_file)
    assert loaded is None

def test_load_cache_wrong_city(temp_cache_file):
    old_city = "Baku"
    city = "London"
    data = {"temp": 25}

    save_cache(old_city, data, cache_file=temp_cache_file)

    loaded = load_cache(city, cache_file=temp_cache_file)
    assert loaded is None

def test_load_cache_invalid_json(temp_cache_file):
    city = "Baku"
    temp_cache_file.parent.mkdir(parents=True, exist_ok=True)
    with open(temp_cache_file, "w", encoding="utf-8") as f:
        f.write("{ invalid json }")

    loaded = load_cache(city, cache_file=temp_cache_file)
    assert loaded is None
