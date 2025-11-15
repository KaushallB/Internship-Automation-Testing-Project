from selenium import webdriver
from conftest import chrome
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_apply_ipo(chrome):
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
        pw.send_keys("Kaushal@12")
        time.sleep(2)

        # Click login button
        login_button = chrome.find_element(By.XPATH, "//button[text()='Login']").click()
        time.sleep(2)

        chrome.get('http://localhost:3000/shares')
        WebDriverWait(chrome,10).until(
            EC.url_to_be("http://localhost:3000/shares")
        )
        print(f"Redirected to: {chrome.current_url}")
        time.sleep(2)

        apply_button = chrome.find_element(By.XPATH, '//*[@id="root"]/div/div[2]/div[2]/div[2]/div/div[2]/main/section/div[2]/div/div[1]/div/svg')  #for this inspect on the apply button that is free and copy its XPATH here
        apply_button.click()
        print("Clicked Apply for Jaskolski-Turcotte")
        time.sleep(2)
        
        current_url=chrome.current_url
        WebDriverWait(chrome,5).until(
            EC.url_to_be(current_url)
        )
        
        kitta_input = chrome.find_element(By.XPATH,'//*[@id="root"]/div/div[2]/div[2]/div[2]/div/div[2]/div[1]/div/div/div[1]/div/input')
        kitta_input.clear()
        kitta_input.send_keys("50")
        print("Entered 50 shares")
        time.sleep(2)
        
        # Check the "I agree to the Terms and Conditions" checkbox
        checkbox = chrome.find_element(By.XPATH, '//*[@id="terms"]')
        checkbox.click()
        print("Checked the Terms and Conditions")
        time.sleep(2)

        # Click the "Submit Application" button
        submit_button = chrome.find_element(By.XPATH,'//*[@id="root"]/div/div[2]/div[2]/div[2]/div/div[2]/div[1]/div/div/button')
        submit_button.click()
        print("Clicked Submit Application")
        time.sleep(5)

    except Exception as e:
        chrome.save_screenshot("IPO_APPLY_ERROR.png")
        print(f"ERror:{e}")
        raise
    