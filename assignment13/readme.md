📌 Facebook Auto Poster using Selenium
Automating Facebook Login & Status Posting with Python + Selenium
🚀 Project Overview
This project automates Facebook login and posts a status update automatically using Python, Selenium WebDriver, and ChromeDriver.
It simulates real user actions:
✔ Opens Facebook
✔ Logs in using provided username/password
✔ Opens the “Create Post” window
✔ Types the status
✔ Clicks “Post”
✔ Leaves browser open for verification
📂 Project Structure
assignment13/
│
├── fb_poster/
│   ├── login.py
│   ├── post_status.py
│   ├── README.md  ← (your file will go here)
│
├── venv/  (your virtual environment)
🛠 Requirements
Install Dependencies
Inside the project folder:
python3 -m venv venv
source venv/bin/activate
pip install selenium
Install ChromeDriver
For Mac M1/M2/M3:
brew install --cask chromedriver
Remove Apple quarantine restrictions:
sudo xattr -rd com.apple.quarantine /opt/homebrew/bin/chromedriver
🔧 How to Run the Script
Step 1 — Activate Virtual Environment
cd assignment13/fb_poster
source ../venv/bin/activate
Step 2 — Run the Auto-Poster
python3 post_status.py
Expected Output
Navigating to facebook.com ...
Locating login fields ...
Clicked login — waiting for home/feed ...
Logged in successfully!
Post box opened!
Typing status ...
Typed status!
Clicking Post ...
Post clicked — check your timeline/feed.
Finished. Leaving browser open for inspection.
📝 Configuration
Inside post_status.py, update your credentials:
FB_EMAIL = "your_email"
FB_PASSWORD = "your_password"
STATUS_TEXT = "Your Facebook automation is working!"
⚙ Features Implemented
✔ Facebook Login Automation
✔ Dynamic wait handling
✔ Works with 2025 Facebook UI
✔ Robust XPath/CSS Selectors
✔ Handles popups & overlays
✔ Avoids Unicode/BMP issues
✔ Safe posting with visible browser
✔ Leaves browser open for user verification
