
# Xpath axes
#-----------
# self
# parent
# child
# ancestor
# descendant
#-----right side
# following
# following-sibling
#-----left side
# preceding
# preceding-sibling

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

service_obj = Service(r"C:\Drivers\chromedriver-win64\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)

driver.get("https://money.rediff.com/gainers/bse/daily/groupall")
#driver.maximize_window()

#self

text_msg=driver.find_element(By.XPATH, "//a[contains(text(),'Rolex Rings')]/self::a").text
print("Self:",text_msg)

#parent

text_msg_p=driver.find_element(By.XPATH, "//a[contains(text(),'Rolex Rings')]/parent::td").text
print("Parent:",text_msg_p)

#child

text_msg_c=driver.find_elements(By.XPATH, "//a[contains(text(),'Rolex Rings')]/ancestor::tr//child::td")
print("Child:",len(text_msg_c))

# Display each child text
print("Child List:")
i=1
for c in text_msg_c:
    print(i,":",c.text)
    i+=1

# for i, element in enumerate(text_msg_c, start=1):
#     print(f"{i}. {element.text}")

#ancestor

text_msg_a=driver.find_element(By.XPATH, "//a[contains(text(),'Rolex Rings')]/ancestor::tr").text
print("Ancestor:",text_msg_a)

#descendant

text_msg_d=driver.find_elements(By.XPATH, "//a[contains(text(),'Rolex Rings')]/ancestor::tr/descendant::td")
print("Descendant:",len(text_msg_d))

# Display each descendant text
print("Descendant List:")
for x, element in enumerate(text_msg_d, start=1):
    print(f"{x}. {element.text}")

#following

text_msg_f=driver.find_elements(By.XPATH, "//a[contains(text(),'Rolex Rings')]/ancestor::tr/following::td")
print("Following:",len(text_msg_f))

# Display each following text
print("Following List:")
for y, element in enumerate(text_msg_f, start=1):
    print(f"{y}. {element.text}")


#following-sibling

text_msg_fs=driver.find_elements(By.XPATH, "//a[contains(text(),'Rolex Rings')]/ancestor::tr/following-sibling::*")
print("Following Sibling:",len(text_msg_fs))

# Display each following-sibling text
print("Following List:")
for z, element in enumerate(text_msg_fs, start=1):
    print(f"{z}. {element.text}")

# preceding

text_msg_pr=driver.find_elements(By.XPATH, "//a[contains(text(),'Rolex Rings')]/ancestor::tr/preceding::td")
print("Preceding:",len(text_msg_pr))

# Display each preceding text
print("Preceding List:")
for y, element in enumerate(text_msg_pr, start=1):
    print(f"{y}. {element.text}")

# preceding-sibling

text_msg_prs=driver.find_elements(By.XPATH, "//a[contains(text(),'Rolex Rings')]/ancestor::tr/preceding-sibling::*")
print("Preceding:",len(text_msg_prs))

# Display each preceding-sibling text
print("Preceding List:")
for z, element in enumerate(text_msg_prs, start=1):
    print(f"{z}. {element.text}")