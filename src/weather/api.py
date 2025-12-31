import requests

def get_weather(city: str) -> dict | None:
    url = f"https://wttr.in/{city}?format=j1"

    try:
        response = requests.get(url, timeout=5)
        data = response.json()
        if response.status_code != 200:
            print("API returned an error")
            return None

        return response.json()

    except requests.exceptions.Timeout:
        print("Timeout error")
        return None
    except requests.exceptions.ConnectionError:
        print("Connection error")
        return None