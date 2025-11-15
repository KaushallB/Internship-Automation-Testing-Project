from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.action_chains import ActionChains
from conftest import chrome,edge,brave
import pytest
import time
import csv 
import json


#Checking Title Of Webpage
def test_1(chrome):
    try:

        chrome.get("http://localhost:3000")

        title=chrome.title

        assert title =="Stock Sense"
    
    except Exception as e:
        chrome.save_screenshot("test_1_failure.png")
        print(f"Test 1 failed:{e}")
        raise 

#Checking URL of the landing page
def test_2(chrome):

    try:
    
        chrome.get("http://localhost:3000/login")

        url=chrome.current_url

        assert url=="http://localhost:3000/login"

    except Exception as e:
        chrome.save_screenshot("test_2_failure.png")
        print(f"Test 2 failed:{e}")
        raise

    
#Checking User Registration
def test_reg(chrome):
        try:
            chrome.get("http://localhost:3000/register")
            print(f"Navigated to : {chrome.current_url}")

            name=chrome.find_element(By.NAME,"name")
            name.clear()
            name.send_keys("Kaushal")
            print("Entered Name")


            email=chrome.find_element(By.NAME,"email")
            email.clear()
            email.send_keys("Kaushalaaa@gmail.com")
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

#Checking Login After Registration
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

#Checking next and previous button works from Stocks List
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


def test_window(brave):
        try:
                brave.get("http://localhost:3000/login")
                time.sleep(3)

                original_window=brave.current_window_handle

                email_input = brave.find_element(By.NAME, "email")
                email_input.clear()
                email_input.send_keys("Kaushalaa@gmail.com")
                print("Entered email")

        
                password_input = brave.find_element(By.NAME, "password")
                password_input.clear()
                password_input.send_keys("Kaushal@123")  
                print("Entered password")

                login_button = brave.find_element(By.XPATH, "//button[text()='Login']")
                login_button.click()
                time.sleep(5)

                try:
                    print("Capturing original window handle")
                    original_window = brave.current_window_handle
                except Exception:
                    print("Couldn't capture original window handle")

                try:
                    print("Opening a new blank tab")
                    brave.execute_script("window.open();")
                    time.sleep(2)
                except Exception:
                    print("Couldn't open a new tab")
                
                try:
                    print(f"Number of window handles after opening new tab: {len(brave.window_handles)}")
                    for window_handle in brave.window_handles:
                        if window_handle != original_window:
                            print(f"Switching to new window handle: {window_handle}")
                            brave.switch_to.window(window_handle)
                            break
                except Exception:
                    print("Couldn't switch to the new window")

                try:
                    print("Navigating to the login page in the new tab")
                    brave.get("http://localhost:3000/buysell")
                    time.sleep(3)
                except Exception:
                    print("Couldn't navigate to the Buysell page in the new tab")
                       
        except Exception as e:
                brave.save_screenshot('Test_Window.png')
                print(f"Test Window Failed:{e}")
                raise 

#Using a csv file to check stock symbols matches or not
def load_csv():
    try:
        with open("C:/Users/Acer/Desktop/intern-stock-market-qa/Selenium/data/symbols.csv") as file:
            lines = file.readlines()  # Reading all lines into a list
            clean_lines=[]
            for line in lines:
                clean=line.strip()
                clean_lines.append(clean) #or [line.strip() for line in lines]
            return  clean_lines
    except FileNotFoundError as e:
        print(f"Error: Could not find symbols.csv at the specified path: {e}")
        raise
    except Exception as e:
        print(f"Error loading CSV file: {e}")
        raise

@pytest.mark.parametrize("stocks",load_csv())
def test_stock_search(edge,stocks):
    try:
                edge.get("http://localhost:3000/login")
                time.sleep(3)

             

                email_input = edge.find_element(By.NAME, "email")
                email_input.clear()
                email_input.send_keys("Kaushalaa@gmail.com")
                print("Entered email")

        
                password_input = edge.find_element(By.NAME, "password")
                password_input.clear()
                password_input.send_keys("Kaushal@123")  
                print("Entered password")

                login_button = edge.find_element(By.XPATH, "//button[text()='Login']")
                login_button.click()
                time.sleep(5)

               
                original_window = edge.current_window_handle
                    
                   

                try:
                    print("Opening a new blank tab")
                    edge.execute_script("window.open();")
                    time.sleep(2)
                except Exception:
                    print("Couldn't open a new tab")
                
                try:
                    for window_handle in edge.window_handles:
                        if window_handle != original_window:
                            print(f"Switching to new window handle: {window_handle}")
                            edge.switch_to.window(window_handle)
                            break
                except Exception:
                    print("Couldn't switch to the new window")

                try:
                    print("Navigating to the login page in the new tab")
                    edge.get("http://localhost:3000/stocks")
                    time.sleep(3)
                except Exception:
                    print("Couldn't navigate to the Buysell page in the new tab")
                
                search=edge.find_element(by=By.XPATH,value='//*[@id="root"]/div/div[2]/div[2]/div[2]/div/div[1]/div[2]/div[1]/div/input')
                search.send_keys(stocks)
    except Exception as e:
                edge.save_screenshot('Test_Search_Failure.png')
                print(f"Test Search Failed:{e}")
                raise 



#Testing for Google Login          
def test_google_login(brave):
    
    try:
         
        brave.get("http://localhost:3000/login")
        time.sleep(2)

    
        button = brave.find_element(By.XPATH,value='//*[@id="google-button"]/div/div/div/div[2]/span[1]')
        button.click()
        time.sleep(2)

        # Saving current window handle
        original_window = brave.current_window_handle

        
        time.sleep(2)

        # Switching to new window
        all_windows = brave.window_handles
        for handle in all_windows:
            if handle != original_window:
                brave.switch_to.window(handle)
                break
        
        print("Switched to Google Sign-In window.")

        email_field=brave.find_element(by=By.NAME,value='identifier')
        email_field.clear()
        email_field.send_keys('021bim013@sxc.edu.np')

        next_btn=brave.find_element(by=By.XPATH,value='//*[@id="identifierNext"]/div/button/span')
        next_btn.click()
        time.sleep(3)

        pw_field=brave.find_element(by=By.CSS_SELECTOR,value='#password > div.aCsJod.oJeWuf > div > div.Xb9hP > input')
        pw_field.clear()
        pw_field.send_keys('Sefutbol@11s')
        next=brave.find_element(by=By.XPATH,value='//*[@id="passwordNext"]/div/button/span')
        next.click()
        time.sleep(3)

        con=brave.find_element(by=By.XPATH,value='//*[@id="yDmH0d"]/c-wiz/div/div[3]/div/div/div[2]/div/div/button/span')
        con.click()
        time.sleep(10)

    except Exception as e:
        time.sleep(5)
        brave.save_screenshot('Test_Google_Login_Failure.png')
        print(f'Test Google Failed {e}')
        raise
        

def test_performance(chrome):
    try:
        chrome.execute_cdp_cmd('Performance.enable',{})

        chrome.get("http://localhost:3000")

        time.sleep(2)

        metrics=chrome.execute_cdp_cmd('Performance.getMetrics',{})
        print(json.dumps(metrics,indent=2))

        #timeline

        # entries=chrome.execute_cdp_cmd('Performance.getTimeline',{})
        #print(json.dumps(entries,indent=2))

    finally:
        chrome.execute_cdp_cmd('Performance.disable',{})
        chrome.quit()
  