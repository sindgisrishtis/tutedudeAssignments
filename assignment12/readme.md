🧪 Selenium Automation Project (Assignment 12)
This project is based on Module 23 – Automation with Selenium.
It demonstrates browser automation using Selenium WebDriver in Python on macOS (M1).
All tasks from Lectures 1 to 9 are implemented with fully working scripts.
📁 Project Structure
assignment12/
│── venv/
│── selenium_scripts/
│     ├── open_url.py
│     ├── google_search.py
│     ├── navigation.py
│     ├── find_elements.py
│     ├── select_links.py
│     ├── refresh_page.py
│     ├── xpath_finder.py
│     ├── get_data.py
│
└── README.md
🚀 Setup Instructions (Mac M1)
1️⃣ Create & activate the virtual environment
python3 -m venv venv
source venv/bin/activate
2️⃣ Install Selenium
pip install selenium
3️⃣ Install ChromeDriver
brew install chromedriver
Verify installation:
which chromedriver
Expected:
/opt/homebrew/bin/chromedriver
🔓 Handling macOS Security Block
If macOS blocks chromedriver:
Option A
Go to System Settings → Privacy & Security
Scroll down → Click Allow Anyway
Option B (Terminal)
sudo xattr -rd com.apple.quarantine /opt/homebrew/bin/chromedriver
Now Selenium can launch Chrome successfully.
🧩 Scripts & Features Implemented
✔️ 1. Opening a URL (open_url.py)
Opens Google using Selenium WebDriver.
Demonstrates launching the browser programmatically.
✔️ 2. Automating Google Search (google_search.py)
Searches for “Selenium Python”
Submits the search
Displays printed confirmation in terminal.
✔️ 3. Automating Navigation (navigation.py)
Includes:
Opening Google
Searching for “Python official website”
Clicking first result
Going back, forward, refreshing
✔️ 4. Finding Elements (find_elements.py)
Demonstrates:
CLASS NAME
TAG NAME
LINK TEXT
PARTIAL LINK TEXT
CSS SELECTOR
Using the website:
http://books.toscrape.com/
✔️ 5. Selecting Links (select_links.py)
Automatically clicks on Travel category link.
✔️ 6. Refreshing Page (refresh_page.py)
Launches Google
Uses Selenium’s .refresh() method
✔️ 7. Finding Elements by XPath (xpath_finder.py)
Extracts book title
Extracts price
Demonstrates XPath queries
✔️ 8. Getting Data from a Page (get_data.py)
Extracts:
Book title
Price
Product description (fallback added)
▶️ Running Any Script
Activate venv and run:
cd selenium_scripts
python3 <script_name>.py
Example:
python3 google_search.py
Chrome will open and perform the automated actions.

