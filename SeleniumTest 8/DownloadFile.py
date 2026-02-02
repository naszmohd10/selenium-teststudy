from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

import os

location=os.getcwd() #rturn current working directory

def chrome_setup():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    # download file in desired location
    preferences={"download.default_directory":location,
                                    "plugins.always_open_pdf_externally":True}
    options.add_experimental_option("prefs", preferences)
    return webdriver.Chrome(options=options)

driver = chrome_setup()
driver.get("https://demo.automationtesting.in/FileDownload.html")

wait = WebDriverWait(driver, 30)

download_btn = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH, "//a[@type='button']")
    )
)

download_btn.click()

time.sleep(3)

driver.quit()