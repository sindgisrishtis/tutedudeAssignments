from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import time

CHROME_PATH = "/opt/homebrew/bin/chromedriver"

service = Service(CHROME_PATH)
driver = webdriver.Chrome(service=service)

driver.get("https://www.google.com")
time.sleep(3)

driver.refresh()
print("Page refreshed")

time.sleep(3)
driver.quit()
