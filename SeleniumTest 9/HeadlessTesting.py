from selenium import webdriver


def headless_chrome():
    ops=webdriver.ChromeOptions()
    ops.headless=True
    driver = webdriver.Chrome(options=ops)
    return driver

def headless_firefox():
    from selenium.webdriver.firefox.service import Service
    serv_obj = Service(r"C:\Drivers\geckodriver-v0.36.0-win64\geckodriver.exe")
    ops = webdriver.FirefoxOptions()
    ops.headless = True
    driver = webdriver.Firefox(service=serv_obj, options=ops)
    return driver

def headless_edge():
    from selenium.webdriver.edge.service import Service
    serv_obj = Service(r"C:\Drivers\edgedriver_win64\msedgedriver.exe")
    ops = webdriver.EdgeOptions()
    ops.headless = True
    driver = webdriver.Edge(service=serv_obj, options=ops)
    return driver



# driver = headless_chrome()
# driver = headless_firefox()
driver = headless_edge()
driver.get("https://www.nopcommerce.com")
print(driver.title)
print(driver.current_url)
driver.close()
