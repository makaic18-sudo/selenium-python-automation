from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
options = Options()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options = options)
driver.maximize_window()
driver.get("https://www.flipkart.com/")
banner = driver.find_element(By.XPATH, "//div[@data-clone = 'false'] ")
print(f"The total banner: {len(banner)}")