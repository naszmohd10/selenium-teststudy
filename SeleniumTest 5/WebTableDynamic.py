from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()
driver.get("https://opensource-demo.orangehrmlive.com/")
driver.maximize_window()

wait = WebDriverWait(driver, 20)

# Username
username = wait.until(EC.visibility_of_element_located(
    (By.NAME, "username")
))
username.send_keys("Admin")

# Password
password = wait.until(EC.visibility_of_element_located(
    (By.NAME, "password")
))
password.send_keys("admin123")

# Login button
login_btn = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//button[@type='submit']")
))
login_btn.click()

# Admin --> user management --> users
admin_menu = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[normalize-space()='Admin']")))
admin_menu.click()

management_menu = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[normalize-space()='User Management']")))
management_menu.click()

user_menu = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='Users']")))
user_menu.click()

rows = wait.until(EC.presence_of_all_elements_located(
    (By.XPATH, "//div[@class='oxd-table-card']")
))
total_rows = len(rows)
print("Total users:",total_rows )

enabled_count = 0
disabled_count = 0
for row in rows:
    status = row.find_element(
        By.XPATH, ".//div[@role='cell'][5]/div"  #.//--> relative search (Search inside the current element, starts from the element you already found)
    ).text

    if status == "Enabled":
        enabled_count += 1
    else:
        disabled_count += 1

print("Enabled Users:", enabled_count)
print("Disabled Users:", disabled_count)

time.sleep(3)