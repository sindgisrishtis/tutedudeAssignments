# 2_parse_bs4.py
import requests
from bs4 import BeautifulSoup

url = "http://books.toscrape.com/"
resp = requests.get(url)
resp.raise_for_status()
soup = BeautifulSoup(resp.text, "html.parser")

print("Page title:", soup.title.string)
first_h1 = soup.find("h1")
print("First H1:", first_h1.get_text(strip=True) if first_h1 else "None")

all_links = soup.find_all("a")
print("Total links on page:", len(all_links))
print("First 5 links:")
for a in all_links[:5]:
    print(" text:", a.get_text(strip=True), " href:", a.get("href"))
