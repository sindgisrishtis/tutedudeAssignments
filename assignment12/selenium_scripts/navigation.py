from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

CHROME_PATH = "/opt/homebrew/bin/chromedriver"

service = Service(CHROME_PATH)
driver = webdriver.Chrome(service=service)

driver.get("https://www.google.com")
time.sleep(2)

search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("Python official website")
search_box.submit()

time.sleep(3)

# Updated selector for first result
results = driver.find_elements(By.TAG_NAME, "h3")

if results:
    results[0].click()
    print("Clicked first result")
else:
    print("No results found")

time.sleep(3)

driver.back()
print("Back")

time.sleep(2)

driver.forward()
print("Forward")

time.sleep(2)

driver.refresh()
print("Page refreshed")

time.sleep(2)
driver.quit()
