from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.action_chains import ActionChains
from conftest import chrome,edge,brave
import pytest
import time
import csv 
import json

#Checking Login After Registration
def test_log(chrome):
    try:
        chrome.execute_cdp_cmd('Performance.enable',{})

        chrome.get("http://localhost:3000/login")
        print(f"Navigated to login page: {chrome.current_url}")
        time.sleep(5)
        
        email_input = chrome.find_element(By.NAME, "email")
        email_input.clear()
        email_input.send_keys("KaushalIntujii@gmail.com")
        print("Entered email")

  
        password_input = chrome.find_element(By.NAME, "password")
        password_input.clear()
        password_input.send_keys("Kaushal@123")  
        print("Entered password")

        
        login_button = chrome.find_element(By.XPATH, "//button[text()='Login']")
        login_button.click()
        time.sleep(5)
        print("Clicked the LOGIN button")

        metrics=chrome.execute_cdp_cmd('Performance.getMetrics',{})
        print(json.dumps(metrics,indent=2))

        
        
    except Exception as e:
        chrome.save_screenshot("Test_Login_Failure.png")
        print(f"Test Login failed: {e}")
        raise

    finally:
        chrome.execute_cdp_cmd('Performance.disable',{})
        chrome.quit()
