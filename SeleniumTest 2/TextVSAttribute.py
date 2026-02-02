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
mailbox=driver.find_element(By.NAME, "Email")
mailbox.clear()
mailbox.send_keys("admin@yourstore.com")

print("result of the text:", mailbox.text)
print("result of the get_attribute:", mailbox.get_attribute("value"))

driver.find_element(By.NAME, "Password").clear()
driver.find_element(By.NAME, "Password").send_keys("admin")

submit=driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
print("result of the login button text:", submit.text)
submit.click()


driver.quit()