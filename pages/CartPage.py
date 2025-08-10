from typing import List
from selenium.webdriver.common.by import By
from pages.BasePage import BasePage
from pages.CheckoutPage import CheckoutPage


class CartPage(BasePage):
    """Cart Page locators"""
    checkout_button = (By.ID, "checkout")
    cart_items = (By.CLASS_NAME, "inventory_item_name")
    verify_cart_header = (By.XPATH, "//span[text()='Your Cart']")
    continue_shopping_button = (By.XPATH, "//*[text()='Continue Shopping']" )
    prod_price = (By.CLASS_NAME, "inventory_item_price")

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

    def click_continue_shopping_button(self):
        self.click_element(self.continue_shopping_button)

    def product_price(self):
        return self.get_text_from_element(self.prod_price)