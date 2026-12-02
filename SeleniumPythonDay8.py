from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.select import Select
options = Options()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options = options)
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
static_dropdown = driver.find_element(By.ID, "dropdown-class-example")
select = Select(static_dropdown)
select.select_by_index(2)
select.select_by_visible_text("Option1")