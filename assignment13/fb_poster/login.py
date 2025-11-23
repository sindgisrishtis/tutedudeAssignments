from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
import time

CHROME_PATH = "/opt/homebrew/bin/chromedriver"
FB_EMAIL = "gtcontinental054@gmail.com"
FB_PASSWORD = "gtcontinental@2005"

service = Service(CHROME_PATH)
driver = webdriver.Chrome(service=service)

driver.get("https://www.facebook.com/")
time.sleep(3)

email_field = driver.find_element(By.ID, "email")
password_field = driver.find_element(By.ID, "pass")

email_field.send_keys(FB_EMAIL)
password_field.send_keys(FB_PASSWORD)
time.sleep(1)

password_field.send_keys(Keys.ENTER)

time.sleep(5)

driver.save_screenshot("fb_login_success.png")
print("Login successful — screenshot saved.")

driver.quit()
