from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://testautomationpractice.blogspot.com/")

doubleclick=driver.find_element(By.XPATH,"//button[contains(text(),'Copy Text')]")

time.sleep(3)

actions = ActionChains(driver)
actions.double_click(doubleclick).perform()

time.sleep(3)

driver.quit()
