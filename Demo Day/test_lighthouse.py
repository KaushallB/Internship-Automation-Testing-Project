from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os

""" 
def test_1():
    try:
        chrome_options=Options()
        chrome_options.add_argument('--remote-debugging-port=9222')
        

        driver=webdriver.Chrome(options=chrome_options)
        url="http://localhost:3000"
        driver.get(url)
        time.sleep(5)

        command=f'lighthouse {url} --port=9222 --output=html --ouptut-path=lighthouse.html'

        os.system(command)

        driver.quit()
    except Exception as e:
        print(f"Error Occured:{e}")
        driver.save_screenshot("Lighthousefail.png")
        raise
""" 

def test_2():
    try:
        chrome_options = Options()
        chrome_options.add_argument('--remote-debugging-port=9222')

        driver = webdriver.Chrome(options=chrome_options)      
        url = "http://localhost:3000"
        driver.get(url)
        
        # Wait for the email input field to be visible
        email_input = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.NAME, "email"))
        )
        email_input.clear()
        email_input.send_keys("KaushalIntujii@gmail.com")
        print("Entered email")

        # Wait for the password input field to be visible
        password_input = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.NAME, "password"))
        )
        password_input.clear()
        password_input.send_keys("Kaushal@123")
        print("Entered password")

        login_button = driver.find_element(By.XPATH, "//button[text()='Login']")
        ActionChains(driver)\
            .move_to_element(login_button)\
            .pause(2)\
            .click()\
            .perform()

        time.sleep(2)

        command = f'lighthouse {url} --port=9222 --output=html --output-path=lighthouselogin.html'
        os.system(command)

        driver.quit()
    except Exception as e:
        print(f"Error Occurred: {e}")
        driver.save_screenshot("Lighthousefail.png")
        raise

