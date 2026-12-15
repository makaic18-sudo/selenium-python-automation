import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
options = Options()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options = options)
driver.get("https://www.flipkart.com/")
time.sleep(3)
driver.maximize_window()
logout_closed_button = driver.find_element("xpath", "//button[text()='x']")
logout_closed_button.click()
time.sleep(3)
send_button = driver.find_element("xpath", "//input[@type='text]")
send_button.send_keys("one plus headphones")
time.sleep(3)
first_option = driver.find_element("xpath", "(//form[contains,(@class,'header-form-section')//a[1]])")
print(f"first option of the search box:", {first_option.get_attribute("href")})
print(f"first option of the search box text", {first_option.text})
first_option.click()
print(driver.current_url)