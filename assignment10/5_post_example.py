# 5_post_example.py
import requests

post_url = "https://httpbin.org/post"
payload = {
    "username": "my_test_user",
    "password": "secure_password123",
    "remember_me": "on"
}

try:
    resp = requests.post(post_url, data=payload, timeout=10)
    resp.raise_for_status()
    print("Status:", resp.status_code)
    # httpbin returns a JSON with form, headers etc.
    json_resp = resp.json()
    print("Form received by server:", json_resp.get("form"))
except Exception as e:
    print("POST failed:", e)
