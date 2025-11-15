from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.action_chains import ActionChains
from conftest import chrome,edge,brave
import time
import pytest

def test_log(chrome):
    try:
        
        chrome.get("http://localhost:3000/login")
        print(f"Navigated to login page: {chrome.current_url}")
        time.sleep(5)
        
        email_input = chrome.find_element(By.NAME, "email")
        email_input.clear()
        email_input.send_keys("Kaushalaaa@gmail.com")
        print("Entered email")

  
        password_input = chrome.find_element(By.NAME, "password")
        password_input.clear()
        password_input.send_keys("Kaushal@123")  
        print("Entered password")

        
        login_button = chrome.find_element(By.XPATH, "//button[text()='Login']")
        login_button.click()
        time.sleep(5)
        print("Clicked the LOGIN button")

        expected_url = "http://localhost:3000/dashboard"  
        actual_url = chrome.current_url
        assert actual_url == expected_url
        print(f"Redirected to: {actual_url}")

        
        
    except Exception as e:
        chrome.save_screenshot("Test_Login_Failure.png")
        print(f"Test Login failed: {e}")
        raise
