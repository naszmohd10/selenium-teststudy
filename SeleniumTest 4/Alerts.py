from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver=webdriver.Chrome()

driver.get("https://the-internet.herokuapp.com/javascript_alerts")

alertbutton=driver.find_element(By.XPATH,"//button[normalize-space()='Click for JS Prompt']")
alertbutton.click()

time.sleep(3)

alertwindow=driver.switch_to.alert
print(alertwindow.text) #capture the text from alert

alertwindow.send_keys("Welcome to Selenium")
time.sleep(3)
alertwindow.accept() # close the alert popup with OK button
time.sleep(3)
#alertwindow.dismiss() # close the alert popup with cancel button
driver.quit()