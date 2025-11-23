# 7_price_tracer.py
import re
import time
import requests
from bs4 import BeautifulSoup
from datetime import datetime

PRODUCT_URL = "https://www.amazon.in/Samsung-Galaxy-Smartphone-128GB-Storage/dp/B0DHL98QM2/"
TARGET_PRICE_THRESHOLD = 50000.00
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9"
}

def get_product_details(url, headers):
    try:
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Fetching {url}")
        resp = requests.get(url, headers=headers, timeout=15)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")

        title_tag = soup.find("span", id="productTitle")
        product_name = title_tag.get_text(strip=True) if title_tag else None

        price_span = soup.find("span", class_="a-offscreen")
        if price_span:
            price_text = price_span.get_text(strip=True)
            cleaned = re.sub(r"[₹,]", "", price_text).strip()
            try:
                return product_name, float(cleaned)
            except ValueError:
                print("Price parse failed for:", cleaned)
                return product_name, None

        # fallback
        return product_name, None
    except requests.exceptions.RequestException as e:
        print("Network or HTTP error:", e)
        return None, None

def notify(product_name, current_price):
    print("="*30)
    print("PRICE ALERT")
    print("Product:", product_name)
    print(f"Current price: ₹{current_price:,.2f}")
    print("="*30)

def main():
    # Single run: remove infinite loop for manual testing
    product_name, current_price = get_product_details(PRODUCT_URL, HEADERS)
    if current_price is not None:
        print("Current price:", current_price)
        if current_price <= TARGET_PRICE_THRESHOLD:
            notify(product_name, current_price)
        else:
            print("Price above target.")
    else:
        print("Could not retrieve price.")

if __name__ == "__main__":
    main()
