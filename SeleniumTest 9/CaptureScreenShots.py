from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
import os

import time

driver=webdriver.Chrome()
driver.implicitly_wait(5)

driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()

# driver.save_screenshot(r"C:\Users\nazri\OneDrive\Pictures\test screenshots\screenshot.png") # can specify along with the ss file name
driver.save_screenshot(os.getcwd()+"\\screenshot.png")

# driver.get_screenshot_as_png() driver.get_screenshot_as_base64() -->saves in binary format

driver.quit()


