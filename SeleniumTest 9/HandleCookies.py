from selenium import webdriver
from selenium.webdriver.common.by import By


driver=webdriver.Chrome()
driver.implicitly_wait(5)

driver.get("https://demo.nopcommerce.com/")
driver.maximize_window()

#Capture Cookies from the browser
cookies=driver.get_cookies()
print("Size of cookies:",len(cookies))

# #print information of all cookies in dictionary format
# for cookie in cookies:
#     print(cookie)
#
# #print information of specific cookies
# for cookie in cookies:
#     print("Name:",cookie.get('name'),"Value:",cookie.get('value'))

# Add new cookie
driver.add_cookie({"name":"AnasCookie", "value":"101010101101NZ"})
cookies=driver.get_cookies()
print("Size of cookies after adding new one:",len(cookies))

#print information of all cookies in dictionary format
for cookie in cookies:
     print(cookie)


#Delete specific cookie from the browser
driver.delete_cookie("AnasCookie")
cookies=driver.get_cookies()
print("Size of cookies after deleting new one:",len(cookies))

#print information of all cookies in dictionary format
for cookie in cookies:
     print(cookie)

#Deleting all cookies
driver.delete_all_cookies()
cookies=driver.get_cookies()
print("Size of cookies after deleting all cookies:",len(cookies))

#print information of all cookies in dictionary format
for cookie in cookies:
     print(cookie)


driver.quit()