from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()

driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()

wait = WebDriverWait(driver, 20)
upload_btn=wait.until(EC.presence_of_element_located((By.XPATH,"//input[@id='singleFileInput']")))

driver.execute_script("arguments[0].scrollIntoView({block:'center'});",upload_btn)

upload_btn.send_keys(r"C:\Users\nazri\Downloads\samplefile.pdf")

time.sleep(5)
driver.quit()

