from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.action_chains import ActionChains
from conftest import chrome,edge,brave
import pytest
import time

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
