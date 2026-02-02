from selenium import webdriver
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
import time

from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()

driver.get("https://demo.nopcommerce.com/")
driver.maximize_window()

capt=WebDriverWait(driver,10)
click_result=capt.until(EC.presence_of_element_located((By.LINK_TEXT,"Digital downloads")))
click_result.click()
# time.sleep(5)

# driver.find_element(By.LINK_TEXT,"Digital downloads").click()
# driver.find_element(By.PARTIAL_LINK_TEXT,"Digital").click()


# find total number of links in page
# links=driver.find_elements(By.TAG_NAME,"a")
links=capt.until(EC.presence_of_all_elements_located((By.XPATH,"//a")))
print("Total links found:",len(links))

for link in links:
    print(link.text)

driver.quit()