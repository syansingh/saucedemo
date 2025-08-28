import html
import pytest
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from webdriver_manager.firefox import GeckoDriverManager
from page_objects import page_locators as locators
from page_objects.base_tests import baseTest
from selenium.webdriver.common.by import By
from colorama import Fore,Style
from selenium import webdriver



def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="firefox", help="Type in browser name e.g. chrome OR firefox")


@pytest.fixture(scope="function")
def browser(request):
    browser = request.config.getoption("--browser")
    if browser == 'firefox':
        driver = webdriver.Firefox(service=Service(GeckoDriverManager().install()))
        #driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    else:
        #driver = webdriver.Firefox(service=Service(GeckoDriverManager().install()))
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

    #setup
    driver.maximize_window()
    driver.implicitly_wait(10)
    driver.get(locators.BASE_URL)

    #if request.cls is not None:
    request.cls.driver = driver

    yield driver

    #teardown
    driver.quit()





