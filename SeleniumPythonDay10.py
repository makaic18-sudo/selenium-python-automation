from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
options = Options()
options.add_experimental_option("detach",True)
driver = webdriver.Chrome(options = options)
driver.maximize_window()
driver.get("https://www.flipkart.com/")
banners = driver.find_element(By.XPATH, "//div[@data-clone='false']//a")
print(f"The total banner is:{len(banners)}")
for banner in banners:
    print(banners.get_attribute("href"))
    print(banners.get_attribute("innerHTML"))
    print(banners.get_attribute("outerHTML"))
    break