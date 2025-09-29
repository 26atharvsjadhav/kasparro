import requests
import json
import os

RAPIDAPI_HOST = "appstore-scrapper-api.p.rapidapi.com"
RAPIDAPI_KEY = "f3cc071b68msh99b3a7dd7876d12p1fe551jsn53ab775e884b"

DATA_DIR = os.path.join(os.path.dirname(__file__), "../data")
os.makedirs(DATA_DIR, exist_ok=True)

def search_app(app_name):
    """Search app by name and return first result's ID"""
    url = f"https://{RAPIDAPI_HOST}/v1/app-store-api/search"
    params = {"query": app_name, "num": "1", "lang": "en", "country": "us"}
    headers = {"x-rapidapi-key": RAPIDAPI_KEY, "x-rapidapi-host": RAPIDAPI_HOST}

    response = requests.get(url, headers=headers, params=params)
    if response.status_code != 200:
        raise Exception(f"❌ Search failed: {response.status_code} {response.text}")

    results = response.json()  # <-- it's already a list
    if not results:
        raise Exception(f"❌ No app found for '{app_name}'")
    
    return results[0]["id"]


def fetch_app_details(app_name, out_path=None):
    """Fetch app details by app name and save to JSON"""
    app_id = search_app(app_name)
    url = f"https://{RAPIDAPI_HOST}/v1/app-store-api/detail"
    params = {"id": app_id, "lang": "en", "country": "us"}
    headers = {"x-rapidapi-key": RAPIDAPI_KEY, "x-rapidapi-host": RAPIDAPI_HOST}

    response = requests.get(url, headers=headers, params=params)
    if response.status_code != 200:
        raise Exception(f"❌ Detail fetch failed: {response.status_code} {response.text}")
    
    data = response.json()
    if out_path is None:
        out_path = os.path.join(DATA_DIR, f"{app_name.lower()}_appstore.json")
    
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    
    print(f"✅ App Store data for '{app_name}' saved to {out_path}")
    return data

def fetch_app_reviews(app_id, page=1, out_path=None):
    """Fetch app reviews"""
    url = f"https://{RAPIDAPI_HOST}/v1/app-store-api/reviews"
    params = {"id": app_id, "sort": "mostRecent", "page": page, "country": "us", "lang": "en"}
    headers = {"x-rapidapi-key": RAPIDAPI_KEY, "x-rapidapi-host": RAPIDAPI_HOST}

    response = requests.get(url, headers=headers, params=params)
    if response.status_code != 200:
        raise Exception(f"❌ Reviews fetch failed: {response.status_code} {response.text}")
    
    data = response.json()
    if out_path is None:
        out_path = os.path.join(DATA_DIR, f"reviews_{app_id}_page{page}.json")
    
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    
    print(f"✅ Reviews for app ID '{app_id}' saved to {out_path}")
    return data

if __name__ == "__main__":
    # Test example
    fetch_app_details("Instagram")
