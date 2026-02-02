from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait

import time

driver=webdriver.Chrome()

driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()

wait=WebDriverWait(driver,20)
dropdown_click=wait.until(EC.presence_of_element_located((By.XPATH,"//input[@placeholder='Select an item']")))
driver.execute_script("arguments[0].scrollIntoView({block:'center'});",dropdown_click)
dropdown_click.click()

item_list=driver.find_elements(By.XPATH,"//*[@id='dropdown']/child::div")
print(len(item_list))

for item in item_list:
    if item.text == "Item 10":
        item.click()
        break

time.sleep(3)

driver.quit()