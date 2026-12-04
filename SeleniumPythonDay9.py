from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
options = Options()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options = options)
driver.maximize_window()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
blinking_text = driver.find_element(By.ID, "blinkingText")
print(blinking_text.get_attribute("href"))
