from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.firefox.service import Service
from selenium.webdriver import Keys
import time

service_obj = Service(r"C:\Drivers\geckodriver-v0.36.0-win64\geckodriver.exe")
driver = webdriver.Firefox(service=service_obj)

mywait=WebDriverWait(driver,10) #explicit wait declaration
#mywait=WebDriverWait(driver,10,poll_frequency=2,ignore_exceptions=[Exception])

driver.get("https://www.google.com/")

searchbox = driver.find_element(By.NAME, "q")
searchbox.send_keys("Selenium")
searchbox.send_keys(Keys.ENTER)

search_result=mywait.until(EC.presence_of_element_located((By.XPATH, "//h3[contains(text(),'Selenium')]")))

search_result.click()
time.sleep(2)
driver.quit()
