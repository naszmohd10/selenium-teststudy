from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome() # Selenium Manager handles driver

driver.get("https://testautomationpractice.blogspot.com/")

checkboxes=driver.find_elements(By.XPATH,"//input[@type='checkbox' and contains(@id,'day')]")
print(len(checkboxes))

#1) approch 1 all
# for i in range(len(checkboxes)):
#     checkboxes[i].click()

#2) approch 2 all
for checkbox in checkboxes:
    checkbox.click()

time.sleep(3)

#3) select desire checkboxes
# for checkbox in checkboxes:
#     weekname=checkbox.get_attribute("id")
#     if weekname=="monday" or weekname=="tuesday":
#         checkbox.click()

#4) select the last 2 checkboxes
# totalnumberofelements-2=starting index
# for i in range(len(checkboxes)-2,len(checkboxes)): # range(5,7) ---> (6,7)
#     checkboxes[i].click()


#5) select the first 2 checkboxes
# for i in range(len(checkboxes)):
#     if i<2:
#         checkboxes[i].click()

#6) clearing all checkboxes
for checkbox in checkboxes:
    if checkbox.is_selected():
        checkbox.click()



time.sleep(3)
driver.quit()