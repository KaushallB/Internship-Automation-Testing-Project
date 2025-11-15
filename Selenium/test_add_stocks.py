from selenium import webdriver
from conftest import chrome
import time
from selenium.webdriver.support.select import Select
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_login_and_sell(chrome):

    try:
    
        chrome.get("http://localhost:3000/login")
        print(f"Navigated to login page: {chrome.current_url}")
        time.sleep(2)

    
        email = chrome.find_element(By.NAME, "email")
        email.clear()
        email.send_keys("KaushalB@gmail.com")
        time.sleep(2)

        pw = chrome.find_element(By.NAME, "password")
        pw.clear()
        pw.send_keys("Kaushal@123")
        time.sleep(2)

    
        login_button = chrome.find_element(By.XPATH, "//button[text()='Login']").click()
        print("Clicked Login button")
        time.sleep(10)

        
        chrome.get("http://localhost:3000/stockmanagement")
        WebDriverWait(chrome, 10).until(
            EC.url_to_be("http://localhost:3000/stockmanagement")
        )
        time.sleep(20)

        
    
        add_stock_btn = chrome.find_element(By.XPATH,value='//*[@id="root"]/div/div[2]/div[2]/div[2]/div/div[2]/div/div[1]/button')
        add_stock_btn.click()
        time.sleep(10)

        current_url=chrome.current_url
        WebDriverWait(chrome,5).until(
            EC.url_to_be(current_url)
        )

        symbol=chrome.find_element(By.NAME,value='symbol')
        symbol.clear()
        symbol.send_keys('Intu')
        time.sleep(5)

        company_name=chrome.find_element(By.NAME,value='company_name')
        company_name.clear()
        company_name.send_keys('Intuji')
        time.sleep(5)

        element=chrome.find_element(by=By.XPATH,value='//*[@id="root"]/div/div[2]/div[2]/div[2]/div/div[2]/div[3]/div/form/div[3]/select')
        select=Select(element)
        select.select_by_visible_text('Others')
        time.sleep(2)

        description=chrome.find_element(By.XPATH,value='//*[@id="root"]/div/div[2]/div[2]/div[2]/div/div[2]/div[3]/div/form/div[4]/textarea')
        description.clear()
        description.send_keys('Best IT company in Nepal')
        time.sleep(5)

        save_btn=chrome.find_element(By.XPATH,'//*[@id="root"]/div/div[2]/div[2]/div[2]/div/div[2]/div[3]/div/form/div[5]/button[1]')
        save_btn.click()
        time.sleep(15)
        
    except Exception as e:
        chrome.save_screenshot("AddstocksFailure.png")
        print(f"Error: {str(e)}")
        raise
    


