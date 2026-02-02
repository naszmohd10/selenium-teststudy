from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.firefox.service import Service
from selenium.webdriver import Keys
import time

service_obj = Service(r"C:\Drivers\geckodriver-v0.36.0-win64\geckodriver.exe")
driver = webdriver.Firefox(service=service_obj)
driver.implicitly_wait(10) #seconds implicit wait

driver.get("https://www.google.com/")

searchbox = driver.find_element(By.NAME, "q")
searchbox.send_keys("Selenium")
searchbox.send_keys(Keys.ENTER)

print(">>> Solve CAPTCHA manually if it appears...")
# WAIT until results load after CAPTCHA
first_result = WebDriverWait(driver, 30).until(
    EC.presence_of_element_located((By.XPATH, "(//h3[contains(text(),'Selenium')])[2]/ancestor::a"))
)

print("CAPTCHA solved. Clicking first result...")
first_result.click()
time.sleep(2)
driver.quit()
