import time
import pytest
from utils.common_utils import CommonUtils


@pytest.mark.usefixtures("setup")
class TestSauceDemo:

    @pytest.mark.parametrize(
        ("username", "password", "product1", "product2"),
        [
            ("standard_user", "secret_sauce", "Sauce Labs Backpack", "Sauce Labs Bolt T-Shirt")
        ]
    )
    def test_e2e_order_flow(self, username, password, product1, product2):
        # Step 1: Verify login page
        assert self.login_page.verify_login_page(), "Login Page not displayed!"

        # Step 2: Login
        self.login_page.send_username(username)
        self.login_page.send_password(password)
        product_page = self.login_page.click_login_button()

        # Step 3: Verify product page loaded
        assert product_page.verify_product_page(), "Product Page not displayed!"
        # Step 4: Add multiple products
        products = [product1, product2]
        prices = {}
        for product_name in products:
            time.sleep(5)
            product_page.add_to_cart_by_product_name(product_name)
            prices[product_name] = product_page.get_product_price(product_name)

        # Step 5: Verify cart count matches number of products added
        time.sleep(30)
        cart_count = int(product_page.get_cart_count())
        assert cart_count == len(products), f"Expected cart count {len(products)}, but got {cart_count}"

        # Step 6: Navigate to Cart Page
        cart_page = product_page.click_cart_icon_navigate_to_checkout_page()
        assert cart_page.verify_cart_page(), "Cart Page not displayed!"

        # Step 7: Verify products in cart
        cart_items_text = cart_page.added_items_showing_in_cart()
        for product_name in products:
            time.sleep(2)
            assert product_name in cart_items_text, f"Product {product_name} not found in cart!"

        # Step 8: Click Checkout
        checkout_page = cart_page.click_checkout_button()
        assert checkout_page.verify_checkout_information_page(), "Checkout Information Page not displayed!"

        # Step 9: Fill details
        checkout_page.send_first_name(username)
        checkout_page.send_last_name(password)
        checkout_page.send_postal_code("12345")
        checkout_page.click_continue_button()

        # Step 10: Verify Checkout Overview
        assert checkout_page.verify_checkout_overview_page(), "Checkout Overview Page not displayed!"

        # Step 11: Validate product info and prices
        overview_text = checkout_page.get_items_description()
        for product_name in products:
            assert product_name in overview_text, f"Product {product_name} not found on Overview page!"

        # -- price parsing here --
        subtotal = CommonUtils.extract_price(checkout_page.get_price())
        tax = CommonUtils.extract_price(checkout_page.get_tax_total())
        total = CommonUtils.extract_price(checkout_page.get_total_price())
        expected_subtotal = sum([CommonUtils.extract_price(price) for price in prices.values()])
        CommonUtils.get_logger().info(f"Subtotal: {subtotal}, Tax: {tax}, Total: {total}. Expected Subtotal: {expected_subtotal}")
        assert abs(subtotal - expected_subtotal) < 0.01, f"Expected subtotal {expected_subtotal}, but got {subtotal}"

        expected_total = round(expected_subtotal + tax, 2)
        assert abs(total - expected_total) < 0.01, f"Expected total {expected_total}, but got {total}"

        # Step 12: Finish checkout
        checkout_page.click_finish_button()

        # Step 13: Verify Checkout Complete Page
        assert checkout_page.verify_checkout_complete_page(), "Checkout Complete Page not displayed!"
        order_status = checkout_page.get_order_status()
        CommonUtils.get_logger().info(f"Order Status: {order_status}")
        assert order_status == "Thank you for your order!", "Order completion text mismatch!"

    @pytest.mark.parametrize(
        ("username", "password"),
        [
            ("locked_out_user", "secret_sauce")
        ]
    )
    def test_verify_error_message_for_locked_out_user(self, username, password):
        # Step 1: Verify login page
        assert self.login_page.verify_login_page(), "Login Page not displayed!"

        # Step 2: Login with locked out user
        self.login_page.send_username(username)
        self.login_page.send_password(password)
        self.login_page.click_login_button()

        # Step 3: Verify error message
        error_message = self.login_page.get_error_message()
        CommonUtils.get_logger().info(f"Error Message: {error_message}")
        assert error_message == "Epic sadface: Sorry, this user has been locked out.", "Error message mismatch!"