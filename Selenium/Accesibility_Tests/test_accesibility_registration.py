from selenium import webdriver
from conftest import chrome
from axe_selenium_python import Axe
import time 

def test_home_page(chrome):
    url="http://localhost:3000/register"

    chrome.get(url)
    time.sleep(5)

    axe=Axe(chrome)  #For Accesibility Testing

    axe.inject()

    results=axe.run()

    violations=results['violations']
    print(f"Total Number Of Violations:{len(violations)}\n")
    for violation in violations:
        for node in violation['nodes']:
            print(f"\nElement: {node['html']}")
            print(f"Failure Summary: {node['failureSummary']}")

    chrome.quit()


