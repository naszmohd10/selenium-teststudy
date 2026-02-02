from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time

driver=webdriver.Chrome()

driver.get("https://jqueryui.com/datepicker/")
driver.maximize_window()

# frames=driver.find_element(By.XPATH,"//iframe[@src='/resources/demos/datepicker/default.html']")
# driver.switch_to.frame(frames)
driver.switch_to.frame(0)

#mm/dd/yyyy
# driver.find_element(By.XPATH,"//*[@id='datepicker']").send_keys("07/01/2026")
# time.sleep(3)


# click on expected result
year="2020"
month="January"
day="7"
driver.find_element(By.XPATH,"//*[@id='datepicker']").click()

target_year=int(year) # convert expected year to integer because sting comparison can give wrong result

while True:
    mon=driver.find_element(By.XPATH,"//span[@class='ui-datepicker-month']").text
    yr = driver.find_element(By.XPATH, "//span[@class='ui-datepicker-year']").text
    current_year=int(yr) # convert current year to integer because sting comparison can give wrong result

    if mon==month and current_year==target_year:
        break

# Decide direction
    if current_year<target_year:
        driver.find_element(By.XPATH,"//*[@id='ui-datepicker-div']/div/a[2]/span").click() #Next arrow

    else:
        driver.find_element(By.XPATH,"//*[@id='ui-datepicker-div']/div/a[1]/span").click() #Previous arrow

#select date

dates=driver.find_elements(By.XPATH,"//table[@class='ui-datepicker-calendar']/tbody/tr/td/a")

for date in dates:
    if date.text==day:
        date.click()
        break


time.sleep(5)


driver.quit()