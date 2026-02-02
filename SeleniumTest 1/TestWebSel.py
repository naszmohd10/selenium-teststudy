from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time

service = Service(r"C:\Drivers\chromedriver-win64\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service)

driver.get("https://demo.nopcommerce.com/")
time.sleep(3)


links=driver.find_elements(By.TAG_NAME, "a")
print(len(links))

driver.quit()