from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://testautomationpractice.blogspot.com/")

#driver.find_element(By.XPATH,"//div[@id='HTML2' ]")
min_amount=driver.find_element(By.XPATH,"//*[@id='slider-range']/span[1]")
max_amount=driver.find_element(By.XPATH,"//*[@id='slider-range']/span[2]")

# Scroll to slider
driver.execute_script("arguments[0].scrollIntoView({block:'center'});", min_amount)
time.sleep(1)

print("Location sliders before moving:")
print("Min:",min_amount.location) #{'x': 1167, 'y': 2020}
print("Max:",max_amount.location) #{'x': 1297, 'y': 2020}


act=ActionChains(driver)
act.drag_and_drop_by_offset(min_amount,-18,0).perform()
act.drag_and_drop_by_offset(max_amount,30,0).perform()

print("Location sliders after moving:")
print("Min:",min_amount.location) #Min:0 {'x': 1124, 'y': 2020}
print("Max:",max_amount.location) #Max:500 {'x': 1412, 'y': 2020}



time.sleep(3)

driver.quit()