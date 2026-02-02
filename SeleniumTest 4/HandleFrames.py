from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver=webdriver.Chrome()

driver.get("https://www.selenium.dev/selenium/docs/api/java/index.html")

driver.maximize_window()

#driver.switch_to.frame("Name of the Frame")
driver.find_element(By.LINK_TEXT,"org.openqa.selenium").click()
#driver.switch_to.default_content() #go back to the main page

driver.find_element(By.LINK_TEXT,"Alert").click()

driver.find_element(By.XPATH,"//*[@id='navbar-top-firstrow']/li[8]").click()

time.sleep(3)