from selenium.webdriver.common.by import By

from pages.BasePage import BasePage
from pages.ProductPage import ProductPage


class LoginPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    get_username = (By.ID, "user-name")
    get_password = (By.ID, "password")
    get_login_button = (By.ID, "login-button")
    verify_login = (By.XPATH, "//span[text()='Products']")
    error_message = (By.XPATH, "//h3[@data-test='error']")

    def verify_login_page(self):
        element = self.wait_for_visibility(self.get_username)
        return element.is_displayed()

    def send_username(self, username):
        self.send_keys_to_element(self.get_username, username)

    def send_password(self, password):
        self.send_keys_to_element(self.get_password, password)

    def click_login_button(self):
        self.click_element(self.get_login_button)
        return ProductPage(self.driver)

    def get_error_message(self):
        return self.get_text_from_element(self.error_message)




