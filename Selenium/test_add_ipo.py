from selenium import webdriver
from conftest import chrome
import time
from selenium.webdriver.support.select import Select
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


#User must have admin role to access this page 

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

        
        chrome.get("http://localhost:3000/ipomanagement")
        WebDriverWait(chrome, 10).until(
            EC.url_to_be("http://localhost:3000/ipomanagement")
        )
        time.sleep(20)

        
    
        add_ipo_btn = WebDriverWait(chrome, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//*[@id="root"]/div/div[2]/div[2]/div[2]/div/div[2]/div/div[1]/button'))
        )
        add_ipo_btn.click()        

        element=chrome.find_element(by=By.XPATH,value='//*[@id="root"]/div/div[2]/div[2]/div[2]/div/div[2]/div[3]/div/form/div[1]/select')
        select=Select(element)
        for option in select.options:
            if "KYRXN" in option.text:
                option.click()
                print(f"Selected option: {option.text}")
                break
            else:
                print("Error: Could not find option with KYRXN")

        opendate=chrome.find_element(By.NAME,value='openDateTime')
        opendate.clear()
        opendate.send_keys('2025-04-29 3:12:00')
        time.sleep(5)

        closedate=chrome.find_element(By.NAME,value='closeDateTime')
        closedate.clear()
        closedate.send_keys('2025-04-29 14:12:00')
        time.sleep(5)

        totalshares=chrome.find_element(By.NAME,value='totalShares')
        totalshares.clear()
        totalshares.send_keys('100000')
        time.sleep(5)

        IssuePrice=chrome.find_element(By.NAME,value='issuePrice')
        IssuePrice.clear()
        IssuePrice.send_keys('100')
        time.sleep(5)

        listingdate=chrome.find_element(By.NAME,value='listingDate')
        listingdate.clear()
        listingdate.send_keys('2025-04-29 14:30:00')
        time.sleep(5)

        add_ipo_btn_final= chrome.find_element(By.XPATH,value='//*[@id="root"]/div/div[2]/div[2]/div[2]/div/div[2]/div[3]/div/form/div[7]/button[2]')
        add_ipo_btn_final.click()
        time.sleep(10)

        
    except Exception as e:
        chrome.save_screenshot("AddIPOFailure.png")
        print(f"Error: {str(e)}")
        raise
    


