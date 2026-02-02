from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time

driver=webdriver.Chrome()

driver.get("https://practice.expandtesting.com/hovers")
driver.maximize_window()

first_image=driver.find_element(By.XPATH,"//div[@class='figure']/img[1]")
view_profile=driver.find_element(By.XPATH,".//div[@class='figure']/div/a")

#MouseHover

act=ActionChains(driver)

act.move_to_element(first_image).move_to_element(view_profile).click().perform()

time.sleep(3)