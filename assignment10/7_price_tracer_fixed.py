# 7_price_tracer_fixed.py
import requests
from bs4 import BeautifulSoup
from datetime import datetime
import re

URL = "http://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"
TARGET_PRICE = 20.00  # threshold for notification

def get_price():
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Fetching price...")
    resp = requests.get(URL, timeout=10)
    resp.raise_for_status()

    soup = BeautifulSoup(resp.text, "html.parser")

    # Title
    title = soup.find("h1").get_text(strip=True)

    # Price
    price_tag = soup.find("p", class_="price_color")
    price_text = price_tag.get_text(strip=True)

    # Remove weird characters like Â or £
    cleaned_price = re.sub(r"[^\d.]", "", price_text)

    price_value = float(cleaned_price)

    return title, price_value

def notify(title, price):
    print("=" * 40)
    print(" PRICE ALERT! ")
    print(f" Book: {title}")
    print(f" Current Price: £{price}")
    print("=" * 40)

title, price = get_price()
print("Current Price:", price)

if price <= TARGET_PRICE:
    notify(title, price)
else:
    print("Price above target, no alert triggered.")
