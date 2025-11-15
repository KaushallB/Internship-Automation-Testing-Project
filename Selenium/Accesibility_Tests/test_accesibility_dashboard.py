from selenium import webdriver
from conftest import chrome
from axe_selenium_python import Axe
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_dashboard_accessibility(chrome):
    # Navigate to login page
    chrome.get("http://localhost:3000/login")
    print(f"Navigated to login page: {chrome.current_url}")
    time.sleep(2)

    # Find email and password fields and log in
    email = chrome.find_element(By.NAME, "email")
    email.clear()
    email.send_keys("Kaushalaa@gmail.com")
    time.sleep(2)

    pw = chrome.find_element(By.NAME, "password")
    pw.clear()
    pw.send_keys("Kaushal@123")
    time.sleep(2)

    # Click login button
    login_button = chrome.find_element(By.XPATH, "//button[text()='Login']").click()
    time.sleep(2)

    WebDriverWait(chrome, 10).until(
        EC.url_to_be("http://localhost:3000/dashboard")
    )
    print(f"Redirected to: {chrome.current_url}")
    time.sleep(5)

"""
    # Now perform accessibility testing on the dashboard page
    # Inject Axe for accessibility testing
    axe = Axe(chrome)
    axe.inject()

    # Run the accessibility tests
    results = axe.run()

    # Write results to a file
    axe.write_results(results, 'Accesibililty Guidelines.json')

    # Print the number of violations and the details
    violations = results['violations']
    print(f"Total Number Of Violations: {len(violations)}\n")
    for violation in violations:
        for node in violation['nodes']:
            print(f"\nElement: {node['html']}")
            print(f"Failure Summary: {node['failureSummary']}")

    # Close the browser after the test
    chrome.quit()
"""