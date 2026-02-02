from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver=webdriver.Chrome()

driver.get("https://demo.automationtesting.in/Frames.html")

driver.maximize_window()

driver.find_element(By.XPATH,"//a[normalize-space()='Single Iframe']").click()

outerframe=driver.find_element(By.XPATH,"//iframe[@src='SingleFrame.html']")
driver.switch_to.frame(outerframe)

# innerframe=driver.find_element(By.XPATH,"//iframe[@src='SingleFrames.html']")
# driver.switch_to.frame(innerframe)

driver.find_element(By.XPATH,"//input[@type='text']").send_keys('Test')

time.sleep(3)

driver.quit()