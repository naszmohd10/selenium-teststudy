
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time

driver=webdriver.Chrome()

driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()

# 1) Count number of rows & columns

total_row=driver.find_elements(By.XPATH,"//table[@name='BookTable']/tbody/tr")
print("Total row:",(len(total_row)))
rowt=(len(total_row))

total_col=driver.find_elements(By.XPATH,"//table[@name='BookTable']/tbody/tr[1]/th")
print("Total column:",(len(total_col)))

# 2) Read Specific row & column data

fifdata=driver.find_element(By.XPATH,"//table[@name='BookTable']/tbody/tr[5]/td[1]")
print("Fifth data:",fifdata.text)

# 3) Read all the rows & column data

# all_data=driver.find_elements(By.XPATH,"//table[@name='BookTable']/tbody/tr")
#
# for data in all_data[1:]:  # skip first row using python slicing
#     print(data.text)

# 4) Read data based on condition (List books name whose author is Mukesh)

for r in range(2,rowt +1 ):
    authorName = driver.find_element(By.XPATH, "//table[@name='BookTable']/tbody/tr[" + str(r) + "]/td[2]").text
    if authorName == "Mukesh":
        bookName=driver.find_element(By.XPATH,"//table[@name='BookTable']/tbody/tr["+ str(r) +"]/td[1]").text
        price = driver.find_element(By.XPATH, "//table[@name='BookTable']/tbody/tr[" + str(r) + "]/td[4]").text
        print(bookName," ",authorName,"",price)
