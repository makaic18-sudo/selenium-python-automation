from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
options = Options()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options = options)
driver.maximize_window()
driver.get("https://www.flipkart.com/")
search = driver.find_element("xpath", "//input[@type='text']")
search.send_keys("one plus headphones")