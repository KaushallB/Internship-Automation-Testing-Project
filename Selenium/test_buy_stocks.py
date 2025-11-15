from selenium import webdriver
from conftest import chrome
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select

def test_add_to_watchlist(chrome):
    chrome.get("http://localhost:3000/login")
    print(f"Navigated to login page: {chrome.current_url}")
    time.sleep(2)

    # Find email and password fields and log in
    email = chrome.find_element(By.NAME, "email")
    email.clear()
    email.send_keys("KaushalBik@gmail.com")
    time.sleep(2)

    pw = chrome.find_element(By.NAME, "password")
    pw.clear()
    pw.send_keys("Kaushal@12")
    time.sleep(2)

    # Click login button
    login_button = chrome.find_element(By.XPATH, "//button[text()='Login']").click()
    time.sleep(2)

    chrome.get('http://localhost:3000/buy')
    WebDriverWait(chrome,10).until(
        EC.url_to_be("http://localhost:3000/buy")
    )
    print(f"Redirected to: {chrome.current_url}")
    time.sleep(2)

    element=chrome.find_element(by=By.XPATH,value='//*[@id="root"]/div/div[2]/div[2]/div[2]/div[2]/div[2]/div/div[2]/div[1]/select')
    select=Select(element)
    select.select_by_visible_text('QMBDY')
    time.sleep(2)

    quantity_input = chrome.find_element(By.XPATH, '//*[@id="root"]/div/div[2]/div[2]/div[2]/div[2]/div[2]/div/div[2]/div[3]/input')
    quantity_input.clear()
    quantity_input.send_keys("10")
    print("Entered quantity of 10 shares")
    time.sleep(2)
    
    buy_button = chrome.find_element(By.XPATH, '//*[@id="root"]/div/div[2]/div[2]/div[2]/div[2]/div[1]/div[2]/button')  #for this inspect on the apply button that is free and copy its XPATH here
    buy_button.click()
    print("Clicked Button")
    time.sleep(2)
    
