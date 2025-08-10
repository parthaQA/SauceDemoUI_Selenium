import re

from pages.BasePage import BasePage
from selenium.webdriver.common.by import By


class CheckoutPage(BasePage):
    """Checkout Page locators"""
    checkout_information_header = (By.XPATH, "//span[text()='Checkout: Your Information']")
    checkout_overview_header = (By.XPATH, "//span[text()='Checkout: Overview']")
    checkout_complete_header = (By.XPATH, "//span[text()='Checkout: Complete!']")
    first_name = (By.ID, "first-name")
    last_name = (By.ID, "last-name")
    postal_code = (By.ID, "postal-code")
    continue_button = (By.ID, "continue")
    items_description = (By.CLASS_NAME, "cart_list")
    price = (By.CLASS_NAME, "summary_subtotal_label")
    tax_total = (By.CLASS_NAME, "summary_tax_label")
    total_price = (By.CLASS_NAME, "summary_total_label")
    finish_button = (By.ID, "finish")
    order_status = (By.CLASS_NAME, "complete-header")
    error_msg = (By.XPATH, "//*[text()='Error: First Name is required']")
    item_name = (By.CLASS_NAME, "inventory_item_name")
    cancel_button = (By.XPATH, "//button[text()='Cancel']")

    def __init__(self, driver):
        super().__init__(driver)


    def verify_checkout_information_page(self):
        """Verify checkout page is displayed."""
        element = self.wait_for_visibility(self.checkout_information_header)
        return element.is_displayed()

    def send_first_name(self, first_name):
        """Send first name to the input field."""
        self.send_keys_to_element(self.first_name, first_name)

    def send_last_name(self, last_name):
        """Send last name to the input field."""
        self.send_keys_to_element(self.last_name, last_name)

    def send_postal_code(self, postal_code):
        """Send postal code to the input field."""
        self.send_keys_to_element(self.postal_code, postal_code)

    def click_continue_button(self):
        """Click on continue button."""
        self.click_element(self.continue_button)

    def get_item_name(self):
        return self.get_text_from_element(self.item_name)

    def get_items_description(self):
        """Get items description."""
        return self.get_text_from_element(self.items_description)

    def get_price(self):
        """Get price."""
        txt = self.get_text_from_element(self.price)
        match = re.search(r"\$\d+\.\d+", txt)
        if match:
            total = match.group()
            return total

    def get_tax_total(self):
        """Get tax total."""
        return self.get_text_from_element(self.tax_total)

    def get_total_price(self):
        """Get total price."""
        return self.get_text_from_element(self.total_price)

    def click_finish_button(self):
        """Click on finish button."""
        self.click_element(self.finish_button)

    def verify_checkout_overview_page(self):
        """Verify checkout overview page is displayed."""
        element = self.wait_for_visibility(self.checkout_overview_header)
        return element.is_displayed()

    def verify_checkout_complete_page(self):
        """Verify checkout complete page is displayed."""
        element = self.wait_for_visibility(self.checkout_complete_header)
        return element.is_displayed()

    def get_order_status(self):
        """Get order status."""
        return self.get_text_from_element(self.order_status)

    def get_error_message(self):
        element = self.wait_for_visibility(self.error_msg)
        return element.is_displayed()

    def click_on_cancel_button(self):
        self.click_element(self.cancel_button)



