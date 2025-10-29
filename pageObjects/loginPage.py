import time

from selenium.webdriver.common.by import By

from pageObjects.facebook_Page import FacebookPage
from utils.Commonfiles import BasePage


class LoginPage(BasePage):
    def __init__(self, driver):
        # super().__init__(driver)
        self.driver = driver
        self.username_field = (By.ID, "email")
        self.password_field = (By.ID, "pass")
        self.login_button_field = (By.XPATH, "//button[@name='login']")


    def login(self):
        self.driver.find_element(*self.username_field).send_keys("ajaypatil5297@gmail.com")
        self.driver.find_element(*self.password_field).send_keys("Ajay@1234")
        # self.driver.find_element(*self.login_button_fiel).click()
        self.wait_to_element_clickable(self.login_button_field)
        self.click_element(self.login_button_field)
        facebook = FacebookPage(self.driver)
        return facebook