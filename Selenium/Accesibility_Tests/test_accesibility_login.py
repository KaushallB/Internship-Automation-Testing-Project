from selenium import webdriver
from conftest import chrome
from axe_selenium_python import Axe

def test_home_page(chrome):
    url="http://localhost:3000"

    chrome.get(url)

    axe=Axe(chrome)  #For Accesibility Testing

    axe.inject()

    results=axe.run()

    violations=results['violations']
    print(f"Total Number Of Violations:{len(violations)}")
    for violation in violations:
        for node in violation['nodes']:
            print(f"Element: {node['html']}")
            print(f"\nFailure Summary: {node['failureSummary']}")

    chrome.quit()


