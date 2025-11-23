# 3_extract_books_to_csv.py
import csv
import requests
from bs4 import BeautifulSoup

url = "http://books.toscrape.com/"
resp = requests.get(url)
resp.raise_for_status()
soup = BeautifulSoup(resp.text, "html.parser")

books_data = []
articles = soup.find_all("article", class_="product_pod")
for art in articles:
    title = art.h3.a.get("title")
    price = art.find("p", class_="price_color").get_text(strip=True)
    rating_tag = art.find("p", class_="star-rating")
    rating = rating_tag["class"][-1] if rating_tag else "N/A"
    books_data.append({"Title": title, "Price": price, "Rating": rating})

csv_file = "scraped_books.csv"
if books_data:
    headers = books_data[0].keys()
else:
    headers = ["Title", "Price", "Rating"]

with open(csv_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=headers)
    writer.writeheader()
    writer.writerows(books_data)

print(f"Wrote {len(books_data)} book rows to {csv_file}")
