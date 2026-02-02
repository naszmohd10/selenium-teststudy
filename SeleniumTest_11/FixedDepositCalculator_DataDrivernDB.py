from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time
import mysql.connector


driver = webdriver.Chrome()
driver.implicitly_wait(20)
driver.get("https://www.calculator.com.my/fd-savings")
driver.maximize_window()

try:
    #establish connection to database
    mydb = mysql.connector.connect(
        host="localhost",#can IP address
        port=3306,
        user="root",
        passwd="root",
        database="mydb"
    )
    mycursor = mydb.cursor() # create cursour
    mycursor.execute("select * from caldata") # execute query through cursour
    for row in mycursor:


        depo=row[0]
        inter = row[1]
        period = row[2]
        mv = row[3] #text value

        #passing all the data to the web application

        driver.find_element(By.XPATH,"//*[@id='depositamt']").send_keys(depo)
        driver.find_element(By.XPATH,"//*[@id='annualintrate']").send_keys(inter)
        driver.find_element(By.XPATH,"//*[@id='timeprd']").send_keys(period)
        driver.find_element(By.XPATH,"//*[@id='calculatebtn']").click() #calculate button

        actual_mv_text=driver.find_element(By.XPATH,"//*[@id='maturity']").text
        actual_mv = actual_mv_text.replace("RM", "").replace(",", "").strip() #strip the RM and , from the text

        #validation
        if float(mv) == float(actual_mv):
            print("Test Passed")

        else:
            print("Test Failed")

        #clear the input box to reuse it
        driver.find_element(By.XPATH, "//*[@id='depositamt']").clear()
        driver.find_element(By.XPATH, "//*[@id='annualintrate']").clear()
        driver.find_element(By.XPATH, "//*[@id='timeprd']").clear()

        time.sleep(2)
    mydb.close()
except:
    print("Connection Unsuccessful")

driver.quit()
