from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import time

service_obj = Service(r"C:\Drivers\chromedriver-win64\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)

driver.get("https://www.google.com/")
driver.get("https://www.shopee.com/")

driver.back() #go to google back
time.sleep(2)
driver.forward() #go to shopee back
time.sleep(2)
driver.refresh() #refresh shopee
time.sleep(2)

driver.quit()