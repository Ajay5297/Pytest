import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager

from pageObjects.loginPage import LoginPage


def test_CMS(browserInstance):
    driver = browserInstance
    driver.get("https://www.facebook.com/")
    driver.maximize_window()
    log = LoginPage(driver)
    facebook = log.login()
    facebook.facebook()


