from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://testautomationpractice.blogspot.com/")

# 1. scroll down page by pixel

# driver.execute_script("window.scrollBy(0, 1000)","")
# value=driver.execute_script("return window.pageYOffset;") #capture the pixel y moved value
# print("Number of Pixels moved:",value)
#
# time.sleep(3)

# 2. Scroll down till the element found/visible

chart_element = driver.find_element(By.XPATH,"//*[@id='Stats1']")
driver.execute_script("arguments[0].scrollIntoView({block:'center'});",chart_element) #add {block:'center'} to make the view centre
value=driver.execute_script("return window.pageYOffset;") #capture the pixel y moved value
print("Number of Pixels moved:",value)

time.sleep(3)

# 3. scroll down page till end
# driver.execute_script("window.scrollBy(0,document.body.scrollHeight);")
# value=driver.execute_script("return window.pageYOffset;") #capture the pixel y moved value
# print("Number of Pixels moved:",value)
# time.sleep(3)

# 4. scroll up back to the top
# driver.execute_script("window.scrollBy(0,-document.body.scrollHeight);")
# value=driver.execute_script("return window.pageYOffset;") #capture the pixel y moved value
# print("Number of Pixels moved:",value)
# time.sleep(3)