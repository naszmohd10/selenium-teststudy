#Scenario
#1. Open web browser
#2. Open url (https://admin-demo.nopcommerce.com/login)
#3. Provide email (admin@yourstore.com)
#4. Provide Password (admin)
#5. Click on login
#6. Capture title of the dashboard page. (Actual title)
#7. Verify title of the Page: "Dashboard / nopCommerce administration" (Expected)
#8. Close Browser

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time

# --- Chrome Options to avoid Cloudflare Bot Flag ---
options = Options()
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option('useAutomationExtension', False)

service = Service(r"C:\Drivers\chromedriver-win64\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service, options=options)

# --- Open URL (bypasses CAPTCHA) ---
driver.get("https://admin-demo.nopcommerce.com/login?ReturnUrl=/admin/")
driver.maximize_window() #meximize windows
time.sleep(3)

# --- Perform Login ---
driver.find_element(By.NAME, "Email").clear()
driver.find_element(By.NAME, "Email").send_keys("admin@yourstore.com")

driver.find_element(By.NAME, "Password").clear()
driver.find_element(By.NAME, "Password").send_keys("admin")

#driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
driver.find_element(By.XPATH, "/html/body/div[6]/main/div/section/div/div[2]/div[1]/div/form/div[3]/button").click()
time.sleep(3)


# --- Capture Title ---
act_title = driver.title
exp_title = "Dashboard / nopCommerce administration"

print(f"Actual Title: {act_title}")
time.sleep(3)

# --- Verification ---
if act_title == exp_title:
    print("Login Test Passed")
else:
    print("Login Test Failed")

driver.quit()
