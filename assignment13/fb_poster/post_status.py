# post_status.py
# Robust Facebook auto-poster (Selenium + Chrome)
# WARNING: Use only for education/testing on accounts you control.
# Follow Facebook TOS: prefer Graph API for production automation.

import os
import time
import random
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    TimeoutException,
    NoSuchElementException,
    ElementClickInterceptedException,
    WebDriverException,
)
from selenium.webdriver.common.action_chains import ActionChains

# ---------- CONFIG ----------
CHROMEDRIVER_PATH = "/opt/homebrew/bin/chromedriver"  # your chromedriver path
FB_USERNAME = os.environ.get("FB_USERNAME", "gtcontinental054@gmail.com")
FB_PASSWORD = os.environ.get("FB_PASSWORD", "gtcontinental@2005")
# IMPORTANT: Only use BMP characters (avoid emojis outside BMP) to prevent send_keys issues.
STATUS_TEXT = "Automated test post from Selenium."

HEADLESS = False  # set True if you want headless mode (not recommended while debugging)
IMPLICIT_WAIT = 5
EXPLICIT_WAIT = 20

# ---------- UTIL ----------
def human_sleep(a=0.6, b=1.4):
    time.sleep(random.uniform(a, b))

def init_driver():
    options = webdriver.ChromeOptions()
    if HEADLESS:
        options.add_argument("--headless=new")
    # recommended flags to reduce detection
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--start-maximized")
    service = Service(CHROMEDRIVER_PATH)
    driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(IMPLICIT_WAIT)
    return driver

def safe_js_click(driver, element):
    driver.execute_script("arguments[0].scrollIntoView({block: 'center', inline: 'center'});", element)
    driver.execute_script("arguments[0].click();", element)

# ---------- MAIN ----------
def main():
    driver = init_driver()
    wait = WebDriverWait(driver, EXPLICIT_WAIT)
    try:
        print("Navigating to facebook.com ...")
        driver.get("https://www.facebook.com/")
        human_sleep(1.0, 2.0)

        # --- handle cookie consent if appears ---
        try:
            # Attempts a few common cookie accept texts - adjusts for localized UI
            btn = wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH, "//button[contains(., 'Allow all cookies') or contains(., 'Accept all') or contains(., 'Allow all')]")
                )
            )
            print("Cookie consent found — clicking")
            safe_js_click(driver, btn)
            human_sleep(0.5, 1.2)
        except TimeoutException:
            # no cookie dialog — continue
            pass
        except Exception:
            pass

        # --- log in ---
        print("Locating login fields ...")
        # email
        email_el = wait.until(EC.element_to_be_clickable((By.ID, "email")))
        email_el.clear()
        email_el.send_keys(FB_USERNAME)
        human_sleep(0.3, 0.8)

        # password
        pass_el = wait.until(EC.element_to_be_clickable((By.ID, "pass")))
        pass_el.clear()
        pass_el.send_keys(FB_PASSWORD)
        human_sleep(0.3, 0.8)

        # click login button
        login_btn = wait.until(EC.element_to_be_clickable((By.NAME, "login")))
        safe_js_click(driver, login_btn)
        print("Clicked login — waiting for home/feed ...")
        # wait until feed or profile link visible
        wait.until(
            EC.any_of(
                EC.presence_of_element_located((By.XPATH, "//div[@role='feed']")),
                EC.presence_of_element_located((By.XPATH, "//a[@aria-label='Profile' or contains(@href,'/profile.php')]")),
                EC.url_contains("facebook.com"),
            )
        )
        human_sleep(2.0, 3.0)
        print("Logged in successfully!")

        # --- open composer ---
        # Try a few robust selectors, with fallbacks. We scroll into view and click via JS to avoid intercepts.
        composer = None
        composer_selectors = [
            "//div[@role='button' and (contains(., \"What's on your mind\") or contains(., \"What's on your mind, \"))]",
            "//div[@role='button' and contains(@aria-label, \"Create a post\")]",
            "//div[@role='button' and contains(@aria-label, \"What's on your mind\")]",
            "//div[@role='button' and contains(@aria-placeholder, \"What's on your mind\")]",
            "//div[@aria-label=\"Create a post\"]",
        ]
        for sel in composer_selectors:
            try:
                el = wait.until(EC.element_to_be_clickable((By.XPATH, sel)))
                composer = el
                break
            except TimeoutException:
                continue
            except Exception:
                continue

        if composer is None:
            # As last resort try CSS role=button near feed
            try:
                el = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "div[role='button']")))
                composer = el
            except Exception:
                pass

        if composer is None:
            raise RuntimeError("Could not find the composer button. Facebook UI might be changed or blocked.")

        safe_js_click(driver, composer)
        print("Post box opened!")
        human_sleep(1.0, 2.2)

        # --- find the editable textbox (role=textbox) ---
        # After clicking composer, find contenteditable textbox and either send_keys or set via JS.
        textbox = None
        try:
            textbox = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div[role='textbox'][contenteditable='true']")))
        except TimeoutException:
            # fallback: find any contenteditable element
            try:
                textbox = driver.find_element(By.CSS_SELECTOR, "div[contenteditable='true'][role='textbox']")
            except Exception:
                textbox = None

        if textbox is None:
            # final fallback: search for any contenteditable area
            try:
                textbox = driver.find_element(By.XPATH, "//div[@contenteditable='true' and @role='textbox']")
            except Exception:
                pass

        if textbox is None:
            raise RuntimeError("Could not find the editable post textbox.")

        # scroll into view
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", textbox)
        human_sleep(0.4, 0.9)

        # Try send_keys first (BMP-only text recommended).
        try:
            print("Typing status ...")
            # send as one string is often fine; character loop may be slower but more human-like
            # To avoid ChromeDriver BMP error: ensure string contains BMP characters only.
            textbox.click()
            human_sleep(0.2, 0.6)
            # Use ActionChains to send keys into the focused editable
            ActionChains(driver).move_to_element(textbox).click(textbox).send_keys(STATUS_TEXT).perform()
            human_sleep(0.6, 1.0)
            print("Typed status!")
        except WebDriverException as e:
            # If send_keys fails (e.g., ChromeDriver BMP issue), fall back to JavaScript innerText assignment
            print("send_keys failed, falling back to JS. Error:", e)
            safe_text = STATUS_TEXT.encode("utf-8", "ignore").decode("utf-8")
            driver.execute_script("""
                const el = arguments[0];
                // set text content in contentEditable area
                el.focus();
                el.innerText = arguments[1];
                // dispatch input event so React/Framework picks it up
                el.dispatchEvent(new InputEvent('input', {bubbles: true}));
            """, textbox, safe_text)
            human_sleep(0.6, 1.0)
            print("JS text set as fallback.")

        # --- find and click Post button ---
        post_btn = None
        try:
            # Try common pattern where aria-label == "Post"
            candidates = driver.find_elements(By.XPATH, "//div[@aria-label='Post' or //div[contains(., 'Post')]]")
            # Better: find visible 'Post' buttons and click the enabled one
            post_buttons = driver.find_elements(By.XPATH, "//div[@role='button' and (normalize-space(.)='Post' or @aria-label='Post')]")
            for b in post_buttons:
                if b.is_displayed() and b.is_enabled():
                    post_btn = b
                    break
        except Exception:
            post_btn = None

        if post_btn is None:
            # fallback: find any element with aria-label 'Post'
            try:
                post_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@aria-label='Post']")))
            except Exception:
                # as last resort, try any button-like element in the composer dialog
                buttons = driver.find_elements(By.XPATH, "//div[@role='button']")
                for b in buttons:
                    txt = (b.text or "").strip()
                    if txt.lower() == "post":
                        post_btn = b
                        break

        if post_btn is None:
            raise RuntimeError("Could not find the Post button.")

        # If element click intercepted, use JS click
        try:
            print("Clicking Post ...")
            safe_js_click(driver, post_btn)
            human_sleep(2.0, 3.5)
            print("Post clicked — check your timeline/feed.")
        except ElementClickInterceptedException as e:
            print("ElementClickInterceptedException — trying JS click", e)
            driver.execute_script("arguments[0].click();", post_btn)
            human_sleep(2.0, 3.0)
        except Exception as e:
            print("Unexpected error clicking Post:", e)
            raise

    except Exception as exc:
        print("ERROR:", exc)
    finally:
        print("Finished. Leaving browser open for inspection. Close it manually when done.")
        # Optionally uncomment the next line to close automatically:
        # driver.quit()

if __name__ == "__main__":
    main()
