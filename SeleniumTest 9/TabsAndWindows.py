from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.keys import Keys

import time

driver=webdriver.Chrome()
driver.implicitly_wait(5)

# driver.get("https://demo.nopcommerce.com/")
# driver.maximize_window()
#
# reglink=Keys.CONTROL+Keys.ENTER
# driver.find_element(By.XPATH, "//a[normalize-space()='Register']").send_keys(reglink)
# time.sleep(3)


# ## New tab --> open new tab and switch to the new tab
# driver.maximize_window()
# driver.get("https://demo.nopcommerce.com/")
# driver.switch_to.new_window('tab')
# driver.get("https://www.orangehrm.com/")
# time.sleep(3)

## New tab --> open new window and switch to the new window
driver.maximize_window()
driver.get("https://demo.nopcommerce.com/")
driver.switch_to.new_window('window')
driver.get("https://www.orangehrm.com/")
time.sleep(3)



driver.quit()


