from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.action_chains import ActionChains
from conftest import chrome,edge,brave
import time
import pytest


# DEVICE METRICS
DEVICE_METRICS = {
    "pixel_7": {
        "width": 412,
        "height": 915,
        "deviceScaleFactor": 2.625,
        "mobile": True,
        "screenOrientation": {"type": "portraitPrimary", "angle": 0}
    },
    "iphone_14_pro_max": {
        "width": 430,
        "height": 932,
        "deviceScaleFactor": 3,
        "mobile": True,
        "screenOrientation": {"type": "portraitPrimary", "angle": 0}
    },
    "redmi_note_9": {
        "width": 393,
        "height": 851,
        "deviceScaleFactor": 2.75,
        "mobile": True,
        "screenOrientation": {"type": "portraitPrimary", "angle": 0}
    }
}


# 1. Pixel 7 test on Chrome
def test_pixel7_on_chrome(chrome):
    try:
        chrome.execute_cdp_cmd('Emulation.setDeviceMetricsOverride', DEVICE_METRICS["pixel_7"])
        chrome.get("http://localhost:3000/login")
        time.sleep(3)

        email_input = chrome.find_element(By.NAME, "email")
        email_input.clear()
        email_input.send_keys("KaushalIntuji@gmail.com")

        password_input = chrome.find_element(By.NAME, "password")
        password_input.clear()
        password_input.send_keys("Kaushal@123")

        login_button = chrome.find_element(By.XPATH, "//button[text()='Login']")
        login_button.click()
        time.sleep(3)

        chrome.get_screenshot_as_file('C:/Users/Acer/Desktop/intern-stock-market-qa/Selenium/Screenshots/pixel7_chrome_login.png')

        original_window = chrome.current_window_handle
        chrome.execute_script("window.open();")
        time.sleep(2)

        for window_handle in chrome.window_handles:
            if window_handle != original_window:
                chrome.switch_to.window(window_handle)
                break

        chrome.execute_cdp_cmd('Emulation.setDeviceMetricsOverride', DEVICE_METRICS["pixel_7"])
        chrome.get("http://localhost:3000/dashboard")
        time.sleep(5)

        chrome.get_screenshot_as_file('C:/Users/Acer/Desktop/intern-stock-market-qa/Selenium/Screenshots/pixel7_chrome_dashboard.png')
        print("Pixel 7 (Chrome) test completed.")

    finally:
        chrome.quit()

# 2. iPhone 14 Pro Max test on Edge
def test_iphone14promax_on_edge(edge):
    try:
        edge.execute_cdp_cmd('Emulation.setDeviceMetricsOverride', DEVICE_METRICS["iphone_14_pro_max"])
        edge.get("http://localhost:3000/login")
        time.sleep(3)

        email_input = edge.find_element(By.NAME, "email")
        email_input.clear()
        email_input.send_keys("KaushalIntuji@gmail.com")

        password_input = edge.find_element(By.NAME, "password")
        password_input.clear()
        password_input.send_keys("Kaushal@123")

        login_button = edge.find_element(By.XPATH, "//button[text()='Login']")
        login_button.click()
        time.sleep(3)

        edge.get_screenshot_as_file('C:/Users/Acer/Desktop/intern-stock-market-qa/Selenium/Screenshots/iphone14pro_edge_login.png')

        original_window = edge.current_window_handle
        edge.execute_script("window.open();")
        time.sleep(2)

        for window_handle in edge.window_handles:
            if window_handle != original_window:
                edge.switch_to.window(window_handle)
                break

        edge.execute_cdp_cmd('Emulation.setDeviceMetricsOverride', DEVICE_METRICS["iphone_14_pro_max"])
        edge.get("http://localhost:3000/dashboard")
        time.sleep(5)

        edge.get_screenshot_as_file('C:/Users/Acer/Desktop/intern-stock-market-qa/Selenium/Screenshots/iphone14pro_edge_dashboard.png')
        print("iPhone 14 Pro Max (Edge) test completed.")

    finally:
        edge.quit()

# 3. Redmi Note 9 test on Brave
def test_redminote9_on_brave(brave):
    try:
        brave.execute_cdp_cmd('Emulation.setDeviceMetricsOverride', DEVICE_METRICS["redmi_note_9"])
        brave.get("http://localhost:3000/login")
        time.sleep(3)

        email_input = brave.find_element(By.NAME, "email")
        email_input.clear()
        email_input.send_keys("KaushalIntuji@gmail.com")

        password_input = brave.find_element(By.NAME, "password")
        password_input.clear()
        password_input.send_keys("Kaushal@123")

        login_button = brave.find_element(By.XPATH, "//button[text()='Login']")
        login_button.click()
        time.sleep(3)

        brave.get_screenshot_as_file('C:/Users/Acer/Desktop/intern-stock-market-qa/Selenium/Screenshots/redmi9_brave_login.png')

        original_window = brave.current_window_handle
        brave.execute_script("window.open();")
        time.sleep(2)

        for window_handle in brave.window_handles:
            if window_handle != original_window:
                brave.switch_to.window(window_handle)
                break

        brave.execute_cdp_cmd('Emulation.setDeviceMetricsOverride', DEVICE_METRICS["redmi_note_9"])
        brave.get("http://localhost:3000/dashboard")
        time.sleep(5)

        brave.get_screenshot_as_file('C:/Users/Acer/Desktop/intern-stock-market-qa/Selenium/Screenshots/redmi9_brave_dashboard.png')
        print("Redmi Note 9 (Brave) test completed.")

    finally:
        brave.quit()


def test_ipad_on_chrome(chrome):
    try:
        # iPad device metrics
        ipad_metrics = {
            "width": 768,
            "height": 1024,
            "deviceScaleFactor": 2,
            "mobile": True,
            "screenOrientation": {"type": "portraitPrimary", "angle": 0}
        }

        chrome.execute_cdp_cmd('Emulation.setDeviceMetricsOverride', ipad_metrics)
        chrome.get("http://localhost:3000/login")
        time.sleep(3)

        email_input = chrome.find_element(By.NAME, "email")
        email_input.clear()
        email_input.send_keys("KaushalIntujii@gmail.com")

        password_input = chrome.find_element(By.NAME, "password")
        password_input.clear()
        password_input.send_keys("Kaushal@123")

        login_button = chrome.find_element(By.XPATH, "//button[text()='Login']")
        login_button.click()
        time.sleep(3)

        chrome.get_screenshot_as_file('C:/Users/Acer/Desktop/intern-stock-market-qa/Selenium/Screenshots/ipad_chrome_login.png')

        original_window = chrome.current_window_handle
        chrome.execute_script("window.open();")
        time.sleep(2)

        for window_handle in chrome.window_handles:
            if window_handle != original_window:
                chrome.switch_to.window(window_handle)
                break

        chrome.execute_cdp_cmd('Emulation.setDeviceMetricsOverride', ipad_metrics)
        chrome.get("http://localhost:3000/dashboard")
        time.sleep(5)

        chrome.get_screenshot_as_file('C:/Users/Acer/Desktop/intern-stock-market-qa/Selenium/Screenshots/ipad_chrome_dashboard.png')
        print("iPad (Chrome) test completed.")

    finally:
        chrome.quit()