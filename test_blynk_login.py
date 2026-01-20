from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

service = Service('./chromedriver.exe')
options = webdriver.ChromeOptions()

driver = webdriver.Chrome(service=service, options=options)
try:
    driver.get("https://blynk.cloud/dashboard/login")
    wait = WebDriverWait(driver, 15)

    # Find all "input" tags that are visible
    text_inputs = wait.until(
        lambda d: [el for el in d.find_elements(By.TAG_NAME, "input") if el.is_displayed() and el.get_attribute("type") in ["email", "password"]]
    )
    print(f"Found {len(text_inputs)} visible input fields.")

    # Fill in email and password fields by order (first is email, second is password)
    text_inputs[0].send_keys("test@example.com")
    text_inputs[1].send_keys("FakePassword123")
    print("Filled input fields successfully!")

    # Click the "Log In" button (by visible text)
    login_button = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//span[text()='Log In']/parent::button"))
    )
    login_button.click()
    print("Clicked Log In!")

    time.sleep(2)
except Exception as e:
    print("Something went wrong:", e)
    driver.save_screenshot("login_error.png")
finally:
    driver.quit()