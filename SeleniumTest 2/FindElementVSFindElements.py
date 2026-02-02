from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time

# --- Chrome Options to avoid Cloudflare Bot Flag ---
options = Options()
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option('useAutomationExtension', False)

service_obj = Service(r"C:\Drivers\chromedriver-win64\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)

driver.get("https://demo.nopcommerce.com")
driver.maximize_window()

#find_element - Return single webElement
#1. Locator matching with single webElement
# search_element=driver.find_element(By.XPATH,"//input[@placeholder='Search store']")
# search_element.send_keys("Apple Macbook")
# driver.find_element(By.CSS_SELECTOR,"button[type='submit']").click()
# time.sleep(2)

#2. Locator matching with multiple web elements
# fElement=driver.find_element(By.XPATH,"//footer[@class='footer']//a")
# print(fElement.text)
# print(len(fElement))
#
# for element in fElement:
#     print(element.text)
# time.sleep(2)

#3. Element not available then throw NoSuchElementException
# login_element = driver.find_element(By.LINK_TEXT,"Log in")
# login_element.click()
# time.sleep(2)

#find_elements - Return multiple webElement
#1. Locator matching with multiple webElement
# search_element=driver.find_elements(By.XPATH,"//input[@placeholder='Search store']")
# print(len(search_element))
# search_element[0].send_keys("Apple Macbook Pro")
# driver.find_element(By.CSS_SELECTOR,"button[type='submit']").click()
# time.sleep(2)

#2. Locator matching with multiple web elements
# fElement=driver.find_elements(By.XPATH,"//footer[@class='footer']//a")
# print(len(fElement))
#
# for ele in fElement:
#     print(ele.text)
# time.sleep(2)

#3. Element not available then throw NoSuchElementException
login_element = driver.find_elements(By.LINK_TEXT,"Log in")
print(len(login_element))
login_element[0].click()
time.sleep(2)

