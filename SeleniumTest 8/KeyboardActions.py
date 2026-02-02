from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time

driver = webdriver.Chrome()
driver.implicitly_wait(5)
driver.get("https://text-compare.com/")
driver.maximize_window()

input1=driver.find_element(By.XPATH,"//*[@id='inputText1']")
input2=driver.find_element(By.XPATH,"//*[@id='inputText2']")

input1.send_keys("Welcome to the secret shop!")

actions = ActionChains(driver)

# Ctrl+A
actions.key_down(Keys.CONTROL) #click control
actions.send_keys("A") #parse A
actions.key_up(Keys.CONTROL) #release control
actions.perform()

# Ctrl+C
actions.key_down(Keys.CONTROL).send_keys("C").key_up(Keys.CONTROL).perform()

#Tab
actions.send_keys(Keys.TAB).perform()

# Ctrl+V
actions.key_down(Keys.CONTROL).send_keys("V").key_up(Keys.CONTROL).perform()


time.sleep(3)

driver.quit()