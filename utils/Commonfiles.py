from telnetlib import EC

from selenium.webdriver.support.wait import WebDriverWait


class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def click_element(self, element):
        self.driver.find_element(*element).click()

    def wait_to_element_clickable(self, element):
        return self.wait.until(EC.element_to_be_clickable(element))
