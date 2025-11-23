# 4_download_images.py
import os
import time
from urllib.parse import urljoin
import requests
from bs4 import BeautifulSoup

base_url = "http://books.toscrape.com/"
download_dir = "downloaded_book_covers"
os.makedirs(download_dir, exist_ok=True)

resp = requests.get(base_url)
resp.raise_for_status()
soup = BeautifulSoup(resp.text, "html.parser")
img_tags = soup.find_all("img")
print(f"Found {len(img_tags)} <img> tags. Starting downloads...")

for img in img_tags:
    src = img.get("src")
    if not src:
        continue
    img_url = urljoin(base_url, src)
    filename = os.path.basename(img_url.split("?")[0]) or "image.jpg"
    filepath = os.path.join(download_dir, filename)
    try:
        with requests.get(img_url, stream=True, timeout=10) as r:
            r.raise_for_status()
            with open(filepath, "wb") as f:
                for chunk in r.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
        print("Downloaded:", filename)
    except Exception as e:
        print("Failed:", img_url, "->", e)
    time.sleep(0.5)

print("Done. Images saved to", download_dir)
