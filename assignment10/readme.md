📘 Assignment 10 — Web Scraping (Python, Requests, BeautifulSoup)
This assignment demonstrates different web scraping techniques using Python on a Mac M1 system.
All tasks are implemented using:
requests
BeautifulSoup4
lxml
csv
re
The project experiments with:
✔️ HTTP GET
✔️ Parsing HTML
✔️ Extracting data into CSV
✔️ Downloading images
✔️ Making POST requests
✔️ Passing URL parameters
✔️ A working price tracker
🗂 Project Structure
assignment10/
│── venv/
│── 1_get_request.py
│── 2_parse_bs4.py
│── 3_extract_books_to_csv.py
│── 4_download_images.py
│── 5_post_example.py
│── 6_params_example.py
│── 7_price_tracer_fixed.py
│── scraped_books.csv
│── downloaded_book_covers/
│── README.md
🛠 Setup Instructions (Mac M1)
1️⃣ Create & Activate Virtual Environment
cd /Users/srishtisindgi/tutedudeAssignments/assignment10
python3 -m venv venv
source venv/bin/activate
2️⃣ Install Dependencies
pip install --upgrade pip setuptools wheel
pip install requests beautifulsoup4 lxml
🚀 Scripts Overview
1. GET Request — 1_get_request.py
Demonstrates:
Sending a GET request
Checking response status
Reading HTML content
Detecting encoding
Expected output:
Status Code: 200
Detected encoding: ISO-8859-1
--- HTML (first 500 chars) ---
2. HTML Parsing — 2_parse_bs4.py
Extracts:
Page title
First <h1>
Number of links
First 5 links
3. Extract Data → CSV — 3_extract_books_to_csv.py
Scrapes:
Book title
Price
Rating
Stores into:
scraped_books.csv
4. Image Downloader — 4_download_images.py
Downloads all book cover images using:
Relative URL → Absolute URL conversion (urljoin)
Streaming binary downloads
Saves in:
downloaded_book_covers/
5. POST Request Example — 5_post_example.py
Simulates form submission using:
https://httpbin.org/post
Shows returned JSON form data.
6. GET with URL Parameters — 6_params_example.py
Sends:
params = {"q": "web scraping tutorial python"}
Prints the constructed URL + result snippet.
7. Price Tracker — 7_price_tracer_fixed.py
Fetches book details from BooksToScrape:
Title
Price
Compares price with threshold
Handles encoding issues cleanly (removes symbols like Â).
Example output:
Fetching price...
Current Price: 51.77
Price above target, no alert triggered.
