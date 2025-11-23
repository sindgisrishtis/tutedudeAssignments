# 6_params_example.py
import requests

search_url = "https://www.google.com/search"
params = {
    "q": "web scraping tutorial python",
    "sourceid": "chrome",
    "ie": "UTF-8"
}

try:
    resp = requests.get(search_url, params=params, timeout=10)
    resp.raise_for_status()
    print("Constructed URL:", resp.url)
    print("Status:", resp.status_code)
    print("First 300 chars of result HTML:")
    print(resp.text[:300])
except Exception as e:
    print("Error:", e)
