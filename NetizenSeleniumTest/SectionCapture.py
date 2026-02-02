from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.netizenexperience.com/")

wait=WebDriverWait(driver,20)
#Scroll down till the element found/visible

flexible_element = driver.find_element(By.XPATH,"//div[contains(text(),'Flexible,')]")
driver.execute_script("arguments[0].scrollIntoView({block:'center'});",flexible_element)
# value=driver.execute_script("return window.pageYOffset;") #capture the pixel y moved value
# print("Number of Pixels moved:",value)
print(flexible_element.text)

time.sleep(3)



driver.quit()