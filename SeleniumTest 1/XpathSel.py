from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

serv=Service(r"C:\Drivers\chromedriver-win64\chromedriver-win64\chromedriver.exe")
driver=webdriver.Chrome(service=serv)

driver.get("https://www.google.com")
#driver.maximize_window()

#AbsoluteXpath
driver.find_element(By.XPATH,"/html/body/div[2]/div[4]/form/div[1]/div[1]/div[1]/div[1]/div[2]/textarea").send_keys("Malaysia")
driver.find_element(By.XPATH, "/html/body/div[2]/div[4]/form/div[1]/div[1]/div[1]/div[1]/div[1]").click()

# # --- Capture Title ---
# act_title = driver.find_element(By.XPATH, "/html/body/div[3]/div/div[12]/div[2]/div/div/div/div/div[3]/div[1]/div/div/div/div[1]/div/div").text
# exp_title = "Malaysia"
#
# print(f"Actual Title: {act_title}")
# time.sleep(3)
#
# # --- Verification ---
# if exp_title.lower() in act_title.lower():
#     print("Test Passed")
# else:
#     print("Test Failed")
#
# time.sleep(2)


#RelativeXpath

driver.find_element(By.XPATH,"//*[@id='APjFqb']").send_keys("Malaysia")
driver.find_element(By.XPATH, "/html/body/div[2]/div[4]/form/div[1]/div[1]/div[1]/div[1]/div[1]").click()

# # --- Capture Title ---
act_title = driver.find_element(By.XPATH, "//*[@id='rcnt']/div[2]/div/div/div/div/div[3]/div[1]/div/div/div/div[1]/div/div").text
exp_title = "Malaysia"
#
print(f"Actual Title: {act_title}")
time.sleep(3)
#
# # --- Verification ---
if exp_title.lower() in act_title.lower():
     print("Test Passed")
else:
     print("Test Failed")

time.sleep(2)
driver.quit()
