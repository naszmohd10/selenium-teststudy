from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait

import time

driver=webdriver.Chrome()

driver.get("https://testautomationpractice.blogspot.com/")

wait=WebDriverWait(driver,20)
dclick=wait.until(EC.presence_of_element_located((By.XPATH,"//select[@id='country']")))
dclick_select=Select(dclick)

#Select option from dropdown
# dclick_select.select_by_value('japan')
# dclick_select.select_by_visible_text('Japan')
# dclick_select.select_by_index(6)

# capture all the options and print them

all_options=dclick_select.options
print("Total number of options: ",len(all_options))

# for option in all_options:
#     print(option.text)
#

# select option without using build-in method

# for option in all_options:
#     if option.text=="Japan":
#         option.click()
#         break


all0ptions=driver.find_elements(By.XPATH,'//*[@id="country"]/option')  # if there is no select in html
print(len(all0ptions))

time.sleep(3)

driver.quit()