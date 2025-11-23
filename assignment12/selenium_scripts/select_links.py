from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

CHROME_PATH = "/opt/homebrew/bin/chromedriver"

service = Service(CHROME_PATH)
driver = webdriver.Chrome(service=service)

driver.get("http://books.toscrape.com/")
time.sleep(2)

link = driver.find_element(By.LINK_TEXT, "Travel")
link.click()

print("Opened Travel category")

time.sleep(3)
driver.quit()
