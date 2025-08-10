import time
import pytest
from utils.common_utils import CommonUtils

@pytest.mark.usefixtures("setup")
class TestCheckout:

    @pytest.mark.cart
    @pytest.mark.parametrize("username, password, product_name, value", [
        ("standard_user", "secret_sauce", "Sauce Labs Bolt T-Shirt", "1")])
    def test_verify_user_can_enter_details_and_click_on_continue_button(self, username, password, product_name,
                                                                           value):
        assert self.login_page.verify_login_page(), "Login Page not displayed!"
        self.login_page.send_username(username)
        self.login_page.send_password(password)
        product_page = self.login_page.click_login_button()
        assert product_page.verify_product_page(), "Product Page not displayed!"
        product_page.add_to_cart_by_product_name(product_name)
        cart_count = product_page.get_cart_count()
        CommonUtils.get_logger().info(f"cart_count is {cart_count}")
        assert cart_count == "1"
        cart_page = product_page.click_cart_icon_navigate_to_checkout_page()
        assert cart_page.verify_cart_page(), "Cart Page not displayed!"
        cart_items_text = cart_page.added_items_showing_in_cart()
        assert cart_items_text == product_name
        checkout_page = cart_page.click_checkout_button()
        assert checkout_page.verify_checkout_information_page()
        data = CommonUtils.generate_fake_candidate_data()
        checkout_page.send_first_name(data["username"])
        checkout_page.send_last_name(data["lastname"])
        checkout_page.send_postal_code(data["postalcode"])
        checkout_page.click_continue_button()

    @pytest.mark.cart
    @pytest.mark.parametrize("username, password, product_name, value", [
        ("standard_user", "secret_sauce", "Sauce Labs Bolt T-Shirt", "1")])
    def test_verify_error_when_user_clicks_on_continue_button_without_entering_details(self, username, password, product_name,
                                                                        value):
        assert self.login_page.verify_login_page(), "Login Page not displayed!"
        self.login_page.send_username(username)
        self.login_page.send_password(password)
        product_page = self.login_page.click_login_button()
        assert product_page.verify_product_page(), "Product Page not displayed!"
        product_page.add_to_cart_by_product_name(product_name)
        cart_count = product_page.get_cart_count()
        CommonUtils.get_logger().info(f"cart_count is {cart_count}")
        assert cart_count == "1"
        cart_page = product_page.click_cart_icon_navigate_to_checkout_page()
        assert cart_page.verify_cart_page(), "Cart Page not displayed!"
        cart_items_text = cart_page.added_items_showing_in_cart()
        assert cart_items_text == product_name
        checkout_page = cart_page.click_checkout_button()
        assert checkout_page.verify_checkout_information_page()
        checkout_page.click_continue_button()
        assert checkout_page.get_error_message()

    @pytest.mark.cart
    @pytest.mark.parametrize("username, password, product_name, value", [
        ("standard_user", "secret_sauce", "Sauce Labs Bolt T-Shirt", "1")])
    def test_verify_product_details_at_checkout_overview_page(self, username, password, product_name,
                                                                        value):
        assert self.login_page.verify_login_page(), "Login Page not displayed!"
        self.login_page.send_username(username)
        self.login_page.send_password(password)
        product_page = self.login_page.click_login_button()
        assert product_page.verify_product_page(), "Product Page not displayed!"
        product_page.add_to_cart_by_product_name(product_name)
        cart_count = product_page.get_cart_count()
        CommonUtils.get_logger().info(f"cart_count is {cart_count}")
        assert cart_count == "1"
        cart_page = product_page.click_cart_icon_navigate_to_checkout_page()
        assert cart_page.verify_cart_page(), "Cart Page not displayed!"
        product_price = cart_page.product_price()
        CommonUtils.get_logger().info(f"product price is {product_price}")
        cart_items_text = cart_page.added_items_showing_in_cart()
        assert cart_items_text == product_name
        checkout_page = cart_page.click_checkout_button()
        assert checkout_page.verify_checkout_information_page()
        data = CommonUtils.generate_fake_candidate_data()
        checkout_page.send_first_name(data["username"])
        checkout_page.send_last_name(data["lastname"])
        checkout_page.send_postal_code(data["postalcode"])
        checkout_page.click_continue_button()
        assert checkout_page.get_item_name() == product_name
        CommonUtils.get_logger().info(f"product price from checkout overview page is {checkout_page.get_price()}")
        assert checkout_page.get_price()  == product_price

    @pytest.mark.cart
    @pytest.mark.parametrize("username, password, product_name, value", [
        ("standard_user", "secret_sauce", "Sauce Labs Bolt T-Shirt", "1")])
    def test_verify_user_can_cancel_transactions_from_checkout_overview_page(self, username, password, product_name,
                                                              value):
        assert self.login_page.verify_login_page(), "Login Page not displayed!"
        self.login_page.send_username(username)
        self.login_page.send_password(password)
        product_page = self.login_page.click_login_button()
        assert product_page.verify_product_page(), "Product Page not displayed!"
        product_page.add_to_cart_by_product_name(product_name)
        cart_count = product_page.get_cart_count()
        CommonUtils.get_logger().info(f"cart_count is {cart_count}")
        assert cart_count == "1"
        cart_page = product_page.click_cart_icon_navigate_to_checkout_page()
        assert cart_page.verify_cart_page(), "Cart Page not displayed!"
        product_price = cart_page.product_price()
        CommonUtils.get_logger().info(f"product price is {product_price}")
        cart_items_text = cart_page.added_items_showing_in_cart()
        assert cart_items_text == product_name
        checkout_page = cart_page.click_checkout_button()
        assert checkout_page.verify_checkout_information_page()
        data = CommonUtils.generate_fake_candidate_data()
        checkout_page.send_first_name(data["username"])
        checkout_page.send_last_name(data["lastname"])
        checkout_page.send_postal_code(data["postalcode"])
        checkout_page.click_continue_button()
        checkout_page.click_on_cancel_button()
        assert product_page.verify_product_page(), "Product Page not displayed!"


