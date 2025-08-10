import time

import pytest
from utils.common_utils import CommonUtils

@pytest.mark.usefixtures("setup")
class TestProducts:

    @pytest.mark.parametrize(
        ("username", "password", "product_name"),
        [("standard_user", "secret_sauce", "Sauce Labs Bolt T-Shirt")
        ])
    def test_verify_user_can_add_a_product_to_cart(self, username, password, product_name):
        assert self.login_page.verify_login_page(), "Login Page not displayed!"
        self.login_page.send_username(username)
        self.login_page.send_password(password)
        product_page = self.login_page.click_login_button()
        assert product_page.verify_product_page(), "Product Page not displayed!"
        product_page.add_to_cart_by_product_name(product_name)
        cart_count = product_page.get_cart_count()
        CommonUtils.get_logger().info(f"cart_count is {cart_count}")
        assert cart_count== "1"

    @pytest.mark.parametrize(
        ("username", "password", "product_name"),
        [("standard_user", "secret_sauce", "Sauce Labs Bolt T-Shirt")
         ])
    def test_verify_user_can_remove_a_product_from_cart(self, username, password, product_name):
        assert self.login_page.verify_login_page(), "Login Page not displayed!"
        self.login_page.send_username(username)
        self.login_page.send_password(password)
        product_page = self.login_page.click_login_button()
        assert product_page.verify_product_page(), "Product Page not displayed!"
        product_page.add_to_cart_by_product_name(product_name)
        cart_count = product_page.get_cart_count()
        CommonUtils.get_logger().info(f"cart_count is {cart_count}")
        assert cart_count == "1"
        assert product_page.remove_product_from_cart(product_name)


