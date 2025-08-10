import time

from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By

from pages.BasePage import BasePage
from pages.CartPage import CartPage


class ProductPage(BasePage):

    """Product Page locators"""
    cart_count = (By.CLASS_NAME, "shopping_cart_badge")
    cart_link = (By.CLASS_NAME, "shopping_cart_link")
    product_header = (By.XPATH, "//span[text()='Products']")

    def __init__(self, driver):
        super().__init__(driver)

    def verify_product_page(self):
        """Verify product page is displayed."""
        element = self.wait_for_visibility(self.product_header)
        return element.is_displayed()

    def add_to_cart_by_product_name(self, product_name):
        """Add product to cart by product name."""
        time.sleep(2)
        product_add_to_cart = (By.XPATH, "//div[text()='"+product_name+"']/ancestor::div[contains(@class, 'inventory_item')]//button")
        self.click_element(product_add_to_cart)


    def get_product_price(self,product_name):
        product_price = (By.XPATH, "//div[text()='"+product_name+"']/ancestor::div[contains(@class, 'inventory_item_description')]//div[@class='inventory_item_price']")
        return self.get_text_from_element(product_price)


    def get_cart_count(self):
        """Get the cart count."""
        time.sleep(2)
        return self.get_text_from_element(self.cart_count)

    def click_cart_icon_navigate_to_checkout_page(self):
        """Click on cart icon and navigate to checkout page."""
        self.click_element(self.cart_link)
        return CartPage(self.driver)

    def click_on_remove_button_of_product(self, product_name):
        remove_button = (By.XPATH, "//div[text()='"+product_name+"']/ancestor::div[contains(@class, 'inventory_item')]//button")
        self.click_element(remove_button)

    def remove_product_from_cart(self, product_name):
        value = self.get_text_from_element(self.cart_count)
        print("cart items", value)
        remove_button = (By.XPATH, "//div[text()='" + product_name + "']/ancestor::div[contains(@class, 'inventory_item')]//button")
        self.click_element(remove_button)
        try:
            self.driver.find_element(*self.cart_count)
        except NoSuchElementException:
            return True




