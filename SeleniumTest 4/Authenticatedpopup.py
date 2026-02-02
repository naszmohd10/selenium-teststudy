from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver=webdriver.Chrome()

driver.get("https://admin:admin@the-internet.herokuapp.com/basic_auth")

driver.maximize_window()

time.sleep(3)
