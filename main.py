from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from time import time

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach",True)

driver = webdriver.Chrome()
driver.get("https://orteil.dashnet.org/experiments/cookie/")
cookie = driver.find_element(By.ID, "cookie")
elements = ["buyCursor", "buyGrandma", "buyFactory", "buyMine", "buyShipment", "buyAlchemy\\ lab", "buyPortal",
            "buyTime\\ machine"]
timeout = time() + 180
checktime = time() + 5
while time() < timeout:
    cookie.click()
    money = int(driver.find_element(By.ID, "money").text)
    buy = {}
    payment = {}
    if time() > checktime:
        for element in elements:
           buy[element]= int(driver.find_element(By.ID,element).text.split("\n")[0].split(" ")[-1].replace(",", "").strip())
        for key,value in buy.items():
            if value < money:
                payment[key] = value
        driver.find_element(By.ID, max(payment)).click()
        checktime +=5

driver.close()