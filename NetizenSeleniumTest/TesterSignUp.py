from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.netizentesting.com/")

wait = WebDriverWait(driver, 15)


be_tester = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH, "//a[normalize-space()='Be a Tester']")
    )
)
be_tester.click()


main_window = driver.current_window_handle


signup_button = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH, "//c-button[@params='event: routeToAlchemer']")
    )
)
signup_button.click()

wait.until(lambda d: len(d.window_handles) > 1)

# Switch to new window
for window in driver.window_handles:
    if window != main_window:
        driver.switch_to.window(window)
        break


paid_tester_text = wait.until(
    EC.visibility_of_element_located(
        (By.XPATH, "//span[contains(text(),'Paid Tester')]")
    )
)
print(paid_tester_text.text)

time.sleep(2)

wait.until(EC.presence_of_element_located((By.XPATH, "(//div)[7]")))

insert_name = driver.find_element(
    By.XPATH, "//input[contains(@title,'Full name')]"
)

insert_name.send_keys("Akmal Anas Mohd")

insert_email = driver.find_element(
    By.XPATH, "//input[contains(@title,'email address')]"
)

insert_email.send_keys("nasz.mohd10@gmail.com")

insert_birthyear = driver.find_element(
    By.XPATH, "//input[contains(@title,'birth year')]"
)

insert_birthyear.send_keys("1999")

time.sleep(3)

driver.quit()
