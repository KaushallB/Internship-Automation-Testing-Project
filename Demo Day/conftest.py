import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options as ChromeOptions
import time

@pytest.fixture()
def chrome():
    options = webdriver.ChromeOptions()
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    options.accept_insecure_certs = True  # Handle self-signed certificates
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()), options=options
    )
    options.add_argument('--headless') #to prevent opening another window
    options.add_argument('--disable-gpu')
    options.add_argument('----no-sandbox')
    options.add_argument('--enable-logging')
    options.add_argument('--v=1')
    options.add_argument('disable-dev-shm-usage')
    

    yield driver

@pytest.fixture()
def edge():
    driver=webdriver.Edge()
    driver.maximize_window()
    yield driver

@pytest.fixture
def brave():
    
    brave_options = ChromeOptions()
    brave_options.binary_location = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
    driver = webdriver.Chrome(options=brave_options)
    driver.maximize_window()
    driver.implicitly_wait(10)  # Implicit wait for reliability
    yield driver
    #driver.quit()  # Uncommented to ensure cleanup



