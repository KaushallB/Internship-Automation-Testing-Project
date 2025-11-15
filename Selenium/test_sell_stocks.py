from selenium import webdriver
from conftest import chrome
import time
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_login_and_sell(chrome):

    try:
    
        chrome.get("http://localhost:3000/login")
        print(f"Navigated to login page: {chrome.current_url}")
        time.sleep(2)

        # Find email and password fields and log in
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

        
        chrome.get("http://localhost:3000/portfolio/holdings")
        WebDriverWait(chrome, 10).until(
            EC.url_to_be("http://localhost:3000/portfolio/holdings")
        )
        print(f"Redirected to Your Holdings page: {chrome.current_url}")
        time.sleep(20)

   
   
        sell_button = chrome.find_element(By.XPATH,value='//*[@id="root"]/div/div[2]/div[2]/div[2]/div/div[2]/div[2]/button')
        sell_button.click()
        time.sleep(10)

        current_url=chrome.current_url
        WebDriverWait(chrome,5).until(
            EC.url_to_be(current_url)
        )

        qty=chrome.find_element(By.XPATH,value='//*[@id="root"]/div/div[2]/div[2]/div[2]/div/div[2]/form/div[2]/input')
        qty.clear()
        qty.send_keys(10)
        time.sleep(5)

        sell_btn=chrome.find_element(By.XPATH,'//*[@id="root"]/div/div[2]/div[2]/div[2]/div/div[2]/form/div[3]/button[2]')
        sell_btn.click()
        time.sleep(15)
        
    except Exception as e:
        chrome.save_screenshot("Sell_failure.png")
        print(f"Error: {str(e)}")
        raise
    


