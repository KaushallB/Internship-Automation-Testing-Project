from selenium import webdriver
from conftest import chrome
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_add_stock_by_search(chrome):
    try:
        
        chrome.get("http://localhost:3000/login")
        chrome.maximize_window()
        time.sleep(2)

        email = chrome.find_element(By.NAME, "email")
        email.clear()
        email.send_keys("KaushalBiku@gmail.com")

        pw = chrome.find_element(By.NAME, "password")
        pw.clear()
        pw.send_keys("Kaushal@123")

        login_button = chrome.find_element(By.XPATH, "//button[text()='Login']")
        login_button.click()
        time.sleep(5)

        chrome.get("http://localhost:3000/stocks")
        WebDriverWait(chrome, 10).until(
            EC.url_to_be("http://localhost:3000/stocks")
        )
        time.sleep(5)

        
        search_box =chrome.find_element(by=By.XPATH, value='//*[@id="root"]/div/div[2]/div[2]/div[2]/div/div[1]/div[2]/div[1]/div/input')
        search_box.clear()
        search_box.send_keys("LZJXP")  
        time.sleep(5)

        add_button=chrome.find_element(by=By.CSS_SELECTOR, value='#root > div > div.h-screen.flex.overflow-hidden > div.flex-1.flex.flex-col > div.flex-1.overflow-auto.bg-\[\#000000\].text-white > div > div.outlet-container.rounded-md.p-4.transition-colors.duration-300.bg-dark-bg.border.border-dark-bg.shadow-md.shadow-black\/30 > main > section > div.overflow-y-auto.h-90.flex-1.scrollbar-hidden.transition-opacity.duration-300 > div > div:nth-child(1) > div > svg')
        add_button.click()
        time.sleep(5)

        print("Stock searched and added successfully!")

    except Exception as e:
        chrome.save_screenshot("SEARCH_ADD_ERROR.png")
        print(f"Error: {e}")
        raise