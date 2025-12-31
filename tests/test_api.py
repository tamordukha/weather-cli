import pytest
from unittest.mock import patch, MagicMock
import requests
from weather.api import get_weather

@patch("weather.api.requests.get")
def test_invalid_city():
    # создаём фейковый ответ API
    fake_response = MagicMock()
    fake_response.json.return_value = {
        "data": {"error": [{"msg": "city not found"}]}
    }

    # подменяем requests.get, чтобы возвращал fake_response
    with patch("weather.api.requests.get", return_value=fake_response):
        result = get_weather("FakeCity123")
        assert result is None

@patch("weather.api.requests.get")
def test_timeout(mock_get):
    mock_get.side_effect = requests.exceptions.Timeout
    loaded = get_weather("Baku")
    assert loaded is None








