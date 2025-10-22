from selenium import webdriver
from selenium.webdriver.common.by import By
from time import time, sleep

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("http://orteil.dashnet.org/experiments/cookie/")

cookie = driver.find_element(By.ID, "cookie")

upgrades = {
    "Time machine": "#buyTime\\ machine",
    "Portal": "#buyPortal",
    "Alchemy lab": "#buyAlchemy\\ lab",
    "Shipment": "#buyShipment",
    "Mine": "#buyMine",
    "Factory": "#buyFactory",
    "Grandma": "#buyGrandma",
    "Cursor": "#buyCursor"
}

timeout = time() + 20
check_interval = 5
next_check = time() + check_interval

while time() < timeout:
    cookie.click()

    if time() >= next_check:
        money = driver.find_element(By.ID, "money").text.replace(",", "")
        money = int(money) if money else 0

        affordable = {}
        for name, selector in upgrades.items():
            try:
                element = driver.find_element(By.CSS_SELECTOR, selector + " b")
                cost_text = element.text.split(" ")[-1].replace(",", "")
                cost = int(cost_text)
                if money >= cost:
                    affordable[cost] = driver.find_element(By.CSS_SELECTOR, selector)
            except:
                continue

        if affordable:
            max_affordable = max(affordable)
            affordable[max_affordable].click()

        next_check = time() + check_interval

driver.quit()
