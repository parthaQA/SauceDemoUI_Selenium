from typing import List
from selenium.webdriver.common.by import By
from pages.BasePage import BasePage
from pages.CheckoutPage import CheckoutPage


class CartPage(BasePage):
    """Cart Page locators"""
    checkout_button = (By.ID, "checkout")
    cart_items = (By.CLASS_NAME, "cart_list")
    verify_cart_header = (By.XPATH, "//span[text()='Your Cart']")

    def __init__(self, driver):
        super().__init__(driver)

    def verify_cart_page(self):
        """Verify cart page is displayed."""
        element = self.wait_for_visibility(self.verify_cart_header)
        return element.is_displayed()


    def added_items_showing_in_cart(self):
        return self.get_text_from_element(self.cart_items)

    def click_checkout_button(self):
        self.click_element(self.checkout_button)
        return CheckoutPage(self.driver)