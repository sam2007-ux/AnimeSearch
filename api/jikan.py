import requests

BASE_URL = "https://api.jikan.moe/v4/anime"

def search_anime(query):
    params = {
        "q": query,
        "limit": 10
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)

        if response.status_code != 200:
            print(f"Error: Received status code {response.status_code}")
            return []

        data = response.json()
        results = data.get("data", [])
        return results

    except requests.exceptions.ConnectionError:
        print("No internet connection.")
        return []

    except requests.exceptions.Timeout:
        print("Request timed out.")
        return []

    except requests.exceptions.RequestException as e:
        print(f"Something went wrong: {e}")
        return []