from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

service_obj = Service(r"C:\Drivers\chromedriver-win64\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)

driver.get("https://opensource-demo.orangehrmlive.com/")
driver.maximize_window()

time.sleep(3)


driver.find_element(By.CSS_SELECTOR, "a[href*='orangehrm.com']").click()

time.sleep(5)
driver.close()
time.sleep(3)
#driver.quit()
