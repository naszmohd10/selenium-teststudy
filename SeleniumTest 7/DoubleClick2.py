from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.w3schools.com/tags/tryit.asp?filename=tryhtml5_ev_ondblclick3")

iframe=driver.find_element(By.XPATH,"//*[@id='iframeResult']")
driver.switch_to.frame(iframe)

doubleclick=driver.find_element(By.XPATH,"//button[normalize-space()='Copy Text']")


actions = ActionChains(driver)
actions.double_click(doubleclick).perform()

time.sleep(3)

driver.quit()
