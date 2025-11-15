from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.action_chains import ActionChains
from conftest import chrome,edge,brave
import time
import pytest

#Checking User Registration
def test_reg(chrome):
        try:
            chrome.get("http://localhost:3000/register")    #We can replace the link here
            print(f"Navigated to : {chrome.current_url}")

            name=chrome.find_element(By.NAME,"name")        #We can change the details according to our choice
            name.clear() 
            name.send_keys("Kaushal")
            print("Entered Name")


            email=chrome.find_element(By.NAME,"email")
            email.clear()
            email.send_keys("KaushalB@gmail.com")
            print("Entered Email")

            pw=chrome.find_element(By.NAME,"password")
            pw.clear()
            pw.send_keys("Kaushal@123")
            print("Entered Password")

            repw=chrome.find_element(By.NAME,"password_confirmation")
            repw.clear()
            repw.send_keys("Kaushal@123")
            print("Re-entered Password")

            register=chrome.find_element(By.XPATH,"//button[text()='Sign Up']")
            register.click()
            print("Clicked the Signup Button")
            time.sleep(7)

            expected_url="http://localhost:3000/confirmation"
            actual_url=chrome.current_url
            assert actual_url==expected_url
            print(f"Redicrected to : {actual_url}")

        except Exception as e:
            chrome.save_screenshot("Registration Failure.png")
            print(f"Test Registration failed : {e}")
            raise