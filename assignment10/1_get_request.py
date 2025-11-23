# 1_get_request.py
import requests

url = "http://books.toscrape.com/"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    print("Status Code:", response.status_code)
    print("Detected encoding:", response.encoding)
    print("--- HTML (first 500 chars) ---")
    print(response.text[:500])
except requests.exceptions.RequestException as e:
    print("Request error:", e)
