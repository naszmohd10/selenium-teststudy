from selenium import webdriver
from selenium.webdriver.chrome.service import Service


service_obj = Service(r"C:\Drivers\chromedriver-win64\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)

driver.get("https://www.google.com")

print(driver.title) #Google
print(driver.current_url) #https://www.google.com/
print(driver.page_source)

driver.quit()