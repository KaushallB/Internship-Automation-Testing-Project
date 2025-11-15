from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.action_chains import ActionChains
from conftest import chrome,edge,brave
import time
import pytest

def test_buttons(chrome):
    
    try:
        chrome.get("http://localhost:3000/login")
        print(f"Navigated to login page: {chrome.current_url}")
        time.sleep(2)

        
        email=chrome.find_element(By.NAME, "email")
        email.clear()
        email.send_keys("Kaushalaa@gmail.com")
        time.sleep(2)

        
        pw=chrome.find_element(By.NAME, "password")
        pw.clear()
        pw.send_keys("Kaushal@123")
        time.sleep(2)

        
        login=chrome.find_element(By.XPATH, "//button[text()='Login']").click()
        time.sleep(2)

       
        expected_url = "http://localhost:3000/dashboard"
        actual_url = chrome.current_url
        assert actual_url == expected_url
        print(f"Redirected to: {actual_url}")
        time.sleep(2)

        
        stocks_link = chrome.find_element(By.XPATH, "//a[@href='/stocks']")
        stocks_link.click()
        print("Going to Stocks List Section")
        
       
        expected_stocks_url = "http://localhost:3000/stocks"
        actual_stocks_url = chrome.current_url
        assert actual_stocks_url == expected_stocks_url
        time.sleep(3)

        # Navigating to the last page by clicking "Next" until disabled
        max_pages = 6 # Preventing infinite loop
        next_click = 0
        
        while next_click < max_pages:
                next_button = chrome.find_element(By.XPATH, "//button[text()='Next']")
                if not next_button.is_enabled():
                    print("Reached the last page")
                    break
                next_button.click()
                next_click += 1
                time.sleep(2)
        

        # Waiting for the page to settle before navigating back
        time.sleep(3)
        print(f"On last page, URL: {chrome.current_url}, clicked Next {next_click} times")

        # Navigating back to the first page by clicking "Prev"
        print("Navigating back to the first page")
        prev_attempts = 0
        while prev_attempts < next_click:
                prev_button = chrome.find_element(By.XPATH, "//button[text()='Prev']")
                if not prev_button.is_enabled():
                    print("We are already on the first page")
                    break
                prev_button.click()
                prev_attempts += 1
                time.sleep(2)
           
       
    except Exception as e:
        chrome.save_screenshot("Test_Buttons_Failure.png")
        print(f"Test Buttons failed: {e}")
        raise
