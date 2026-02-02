from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
import time

from selenium.webdriver.support.wait import WebDriverWait

driver=webdriver.Chrome()

driver.get("https://opensource-demo.orangehrmlive.com/")
driver.maximize_window()

# windowid=driver.current_window_handle
# print(windowid)

wait = WebDriverWait(driver, 10)

link = wait.until(
    EC.presence_of_element_located(
        (By.XPATH, "//a[contains(@href,'orangehrm.com')]")
    )
)

link.click()
window_ids=driver.window_handles

# Approch 1
# parent_id=window_ids[0]
# child_id=window_ids[1]
#
# print(parent_id,child_id)
#
# driver.switch_to.window(child_id)
# print("Title of the Child Window:",driver.title)
#
# driver.switch_to.window(parent_id)
# print("Title of the Parent Window:",driver.title)
#
# time.sleep(3)

# Approch 2

# count = 1
#
# for window_id in window_ids:
#     driver.switch_to.window(window_id)
#     print(f"{count} title: {driver.title}")
#     print(f"window id {count}: {window_id}")
#     count += 1

# Close specific windows browser
for count, window_id in enumerate(window_ids, start=1):
    driver.switch_to.window(window_id)
    print(f"window id {count}: {window_id}")
    if driver.title=="OrangeHRM":
        driver.close()


driver.close()