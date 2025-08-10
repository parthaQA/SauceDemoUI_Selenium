import time
import pytest
from utils.common_utils import CommonUtils

@pytest.mark.usefixtures("setup")
class TestCart:

    @pytest.mark.cart
    @pytest.mark.parametrize("username, password, product_name, value", [
        ("standard_user", "secret_sauce", "Sauce Labs Bolt T-Shirt", "1")])
    def test_added_product_is_showing_in_cart_details_page(self,username, password, product_name, value):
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
        assert cart_items_text==product_name

    @pytest.mark.cart
    @pytest.mark.parametrize("username, password, product_name, value", [
        ("standard_user", "secret_sauce", "Sauce Labs Bolt T-Shirt", "1")])
    def test_verify_user_can_continue_shopping_from_cart_details_page(self, username, password, product_name, value):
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
        cart_page.click_continue_shopping_button()
        assert product_page.verify_product_page(), "Product Page not displayed!"

    @pytest.mark.cart
    @pytest.mark.parametrize("username, password, product_name, value", [
        ("standard_user", "secret_sauce", "Sauce Labs Bolt T-Shirt", "1")])
    def test_verify_user_can_navigate_checkout_page_from_cart_details_page(self, username, password, product_name, value):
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

