from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://testautomationpractice.blogspot.com/")

#driver.find_element(By.XPATH,"//div[@id='HTML2' ]")
source_element=driver.find_element(By.XPATH,"//div[@id='draggable']")
target_element=driver.find_element(By.XPATH,"//div[@id='droppable']")

time.sleep(3)

actions = ActionChains(driver)
actions.drag_and_drop(source_element, target_element).perform()


time.sleep(3)

driver.quit()