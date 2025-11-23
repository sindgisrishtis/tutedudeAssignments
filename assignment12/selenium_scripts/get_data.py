from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

CHROME_PATH = "/opt/homebrew/bin/chromedriver"

service = Service(CHROME_PATH)
driver = webdriver.Chrome(service=service)

driver.get("http://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html")
time.sleep(2)

title = driver.find_element(By.TAG_NAME, "h1").text
print("Title:", title)

price = driver.find_element(By.CLASS_NAME, "price_color").text
print("Price:", price)

# UPDATED DESCRIPTION XPATH
try:
    desc = driver.find_element(By.XPATH, "//div[@id='product_description']/following-sibling::p").text
    print("Description:", desc[:200], "...")
except:
    print("Description not available for this book.")

driver.quit()
