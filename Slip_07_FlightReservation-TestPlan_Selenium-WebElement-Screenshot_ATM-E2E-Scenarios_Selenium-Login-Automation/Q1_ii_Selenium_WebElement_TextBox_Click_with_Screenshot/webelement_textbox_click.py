"""
Selenium WebElement methods: locate a text box, enter text using send_keys(),
click a button using click(), and save an output screenshot.

Install : pip install selenium
Run     : python webelement_textbox_click.py
"""
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.selenium.dev/selenium/web/web-form.html")

# locate text box (by name) and enter text
text_box = driver.find_element(By.NAME, "my-text")
text_box.send_keys("Flight Reservation Test")

# locate submit button (by css selector) and click
button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
button.click()

time.sleep(2)
print("Message after submit :", driver.find_element(By.ID, "message").text)
print("Current URL          :", driver.current_url)

driver.save_screenshot("output_screenshot.png")   # <- attach this image
print("Screenshot saved as output_screenshot.png")
driver.quit()
