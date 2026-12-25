import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.action_chains import ActionChains
options = Options()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options = options)
driver.get("https://www.flipkart.com/")
WebDriverWait(driver, 5, 0.2).until(EC.visibility_of_element_located(By.XPATH, "//button[text()='x']"))
driver.implicitly_wait(3.5)
driver.maximize_window()
logout_closed_button = driver.find_element("xpath", "//button[text()='x']")
logout_closed_button.click()
actions = ActionChains(driver , duration = 2000)
actions.move_to_element(driver.find_element("xpath", "//div[text() = 'More]")).click().perform()
#time.sleep(3)
send_button = driver.find_element("xpath", "//input[@type='text]")
send_button.send_keys("one plus headphones")
#time.sleep(3)
WebDriverWait(driver, 2).until((EC.visibility_of_all_elements_located("xpath", "(//form[contains,(@class,'header-form-section')//a[1]])")))
first_option = driver.find_element("xpath", "(//form[contains,(@class,'header-form-section')//a[1]])")
for index, options in enumerate(first_option):
    print(f"link is present in {index+1} option: {options.get_attribute('href')}")
    print(f"link is present {index+1} options: {options.text}")
    if "headphones" in options.text:
        options.click()
        break
    else:
        print("headphones options not found")