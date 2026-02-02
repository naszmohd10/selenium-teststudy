from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

from SeleniumTest_10 import XLUtils

driver = webdriver.Chrome()
driver.implicitly_wait(20)
driver.get("https://www.calculator.com.my/fd-savings")
driver.maximize_window()

file=r"C:\Users\nazri\OneDrive\Documents\SelTest Doc\caldata.xlsx"
rows=XLUtils.getRowCount(file,"Sheet1")

for r in range(2,rows+1): # capture all the data from the cell from the second row in excel
    depo=XLUtils.readData(file,"Sheet1",r,1)
    inter = XLUtils.readData(file, "Sheet1", r, 2)
    period = XLUtils.readData(file, "Sheet1", r, 3)
    mv = XLUtils.readData(file, "Sheet1", r, 4) #text value

    #passing all the data to the web application

    driver.find_element(By.XPATH,"//*[@id='depositamt']").send_keys(depo)
    driver.find_element(By.XPATH,"//*[@id='annualintrate']").send_keys(inter)
    driver.find_element(By.XPATH,"//*[@id='timeprd']").send_keys(period)
    driver.find_element(By.XPATH,"//*[@id='calculatebtn']").click() #calculate button

    actual_mv_text=driver.find_element(By.XPATH,"//*[@id='maturity']").text
    actual_mv = actual_mv_text.replace("RM", "").replace(",", "").strip() #strip the RM and , from the text

    #validation
    if float(mv) == float(actual_mv):
        XLUtils.writeData(file, "Sheet1", r, 5, "Passed") #write the data in excel
        XLUtils.fillGreenColor(file, "Sheet1", r, 5) #fill it with green color if passed
        XLUtils.writeData(file, "Sheet1", r, 6, actual_mv) # put the actual maturity value

    else:
        XLUtils.writeData(file, "Sheet1", r, 5, "Failed")
        XLUtils.fillRedColor(file, "Sheet1", r, 5)
        XLUtils.writeData(file, "Sheet1", r, 6, actual_mv)

    #clear the input box to reuse it
    driver.find_element(By.XPATH, "//*[@id='depositamt']").clear()
    driver.find_element(By.XPATH, "//*[@id='annualintrate']").clear()
    driver.find_element(By.XPATH, "//*[@id='timeprd']").clear()

    time.sleep(2)

driver.quit()
