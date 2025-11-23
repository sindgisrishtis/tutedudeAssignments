from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

CHROME_PATH = "/opt/homebrew/bin/chromedriver"

service = Service(CHROME_PATH)
driver = webdriver.Chrome(service=service)

driver.get("http://books.toscrape.com/")
time.sleep(2)

# First book by XPath
first_book = driver.find_element(By.XPATH, "//article[@class='product_pod'][1]/h3/a")
print("Book:", first_book.get_attribute("title"))

# Prices
prices = driver.find_elements(By.XPATH, "//p[contains(@class,'price_color')]")
print("First price:", prices[0].text)

driver.quit()
