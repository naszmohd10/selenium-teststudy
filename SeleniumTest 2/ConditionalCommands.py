from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By


service_obj = Service(r"C:\Drivers\chromedriver-win64\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)

driver.get("https://demo.nopcommerce.com/register")
#driver.maximize_window()

#is_displayed()
searchbox=driver.find_element(By.XPATH,"//input[@id='small-searchterms']")

print("Display Status:", searchbox.is_displayed())

#is_enabled()

print("Enable Status:", searchbox.is_enabled())

#is_selected()
rdbutton_male=driver.find_element(By.XPATH,"//input[@id='gender-male']")
rdbutton_female=driver.find_element(By.XPATH,"//input[@id='gender-female']")
print("Male:",rdbutton_male.is_selected())
print("Female:",rdbutton_female.is_selected())

rdbutton_male.click() #Select male radiobutton

print("After selected Male radio button:",rdbutton_male.is_selected())
print("Female radio button:",rdbutton_female.is_selected())

rdbutton_female.click() #Select female radiobutton

print("Male radio button:",rdbutton_male.is_selected())
print("After selected Female radio button:",rdbutton_female.is_selected())

driver.quit()