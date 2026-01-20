from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

service = Service('./chromedriver.exe')
driver = webdriver.Chrome(service=service)
try:
    driver.get("https://blynk.cloud/dashboard/login")
    wait = WebDriverWait(driver, 15)

    # Click "Forgot password?" link
    forgot_link = wait.until(
        EC.element_to_be_clickable((By.LINK_TEXT, "Forgot password?"))
    )
    forgot_link.click()
    print("Clicked the 'Forgot password?' link.")

    # Wait for password reset page to load
    wait.until(EC.url_contains("/dashboard/forgot-pass"))
    time.sleep(1)  # Let the form render

    # Grab the only visible input (should be email)
    reset_inputs = [el for el in driver.find_elements(By.TAG_NAME, "input") if el.is_displayed()]
    print(f"Found {len(reset_inputs)} visible input on reset form.")
    if reset_inputs:
        reset_inputs[0].send_keys("test@example.com")
        print("Filled email field in reset form.")
        time.sleep(2)  # For video/screenshots
    else:
        print("No visible input found on reset form.")

except Exception as e:
    print("Something went wrong:", e)
    driver.save_screenshot("forgot_password_error.png")
finally:
    driver.quit()