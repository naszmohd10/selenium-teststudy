# test case scenario
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

# Object = module.class
service = Service(r"C:\Drivers\chromedriver-win64\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service)
#driver=webdriver.Chrome()  ---> if you already put a driver in the Python Scripts <can comment service and driver object above>


driver.get("https://opensource-demo.orangehrmlive.com/")
time.sleep(4)

driver.find_element(By.NAME, "username").send_keys("Admin")
driver.find_element(By.NAME, "password").send_keys("admin123")
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
time.sleep(4)

act_title=driver.title
exp_title="OrangeHRM"

if act_title == exp_title:
    print("Login Test Passed")
else:
    print("Login Test Failed")

driver.quit()