from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.firefox.service import Service
from selenium.webdriver import Keys
import time

ops=webdriver.FirefoxOptions()
# Disable geolocation
ops.set_preference("geo.enabled", False)

# Auto-deny location permission
ops.set_preference("permissions.default.geo", 2)

# Disable notifications
ops.set_preference("dom.webnotifications.enabled", False)
ops.set_preference("dom.push.enabled", False)

service_obj = Service(r"C:\Drivers\geckodriver-v0.36.0-win64\geckodriver.exe")
driver = webdriver.Firefox(service=service_obj, options=ops)

driver.get("https://whatmylocation.com/")
driver.maximize_window()