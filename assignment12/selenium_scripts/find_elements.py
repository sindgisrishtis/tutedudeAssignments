from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

CHROME_PATH = "/opt/homebrew/bin/chromedriver"

service = Service(CHROME_PATH)
driver = webdriver.Chrome(service=service)

driver.get("http://books.toscrape.com/")
time.sleep(2)

# CLASS NAME
price = driver.find_element(By.CLASS_NAME, "price_color")
print("Price:", price.text)

# TAG NAME
headers = driver.find_elements(By.TAG_NAME, "h3")
print("H3 count:", len(headers))

# LINK TEXT
try:
    poetry = driver.find_element(By.LINK_TEXT, "Poetry")
    print("Found Poetry link")
except:
    print("Could not find Poetry link")

# PARTIAL LINK TEXT
fantasy = driver.find_element(By.PARTIAL_LINK_TEXT, "Fantasy")
print("Found:", fantasy.text)

# CSS SELECTOR
titles = driver.find_elements(By.CSS_SELECTOR, "article.product_pod h3 a")
print("First title:", titles[0].get_attribute('title'))

driver.quit()
