import pytest

from utils.common_utils import CommonUtils

@pytest.mark.usefixtures("setup")
class TestLogin:

    @pytest.mark.parametrize(
        ("username", "password"),
        [
            ("standard_user", "secret_sauce")
        ]
    )
    def test_verify_valid_login(self, username, password):
        assert self.login_page.verify_login_page(), "Login Page not displayed!"
        self.login_page.send_username(username)
        self.login_page.send_password(password)
        product_page = self.login_page.click_login_button()
        assert product_page.verify_product_page(), "Product Page not displayed!"



    @pytest.mark.parametrize(
        ("username", "password"),
        [
            ("partha", "secret_sauce")
        ]
    )
    def test_verify_invalid_login(self, username, password):
        # Step 1: Verify login page
        assert self.login_page.verify_login_page(), "Login Page not displayed!"

        # Step 2: Login with locked out user
        self.login_page.send_username(username)
        self.login_page.send_password(password)
        self.login_page.click_login_button()

        # Step 3: Verify error message
        error_message = self.login_page.get_error_message()
        CommonUtils.get_logger().info(f"Error Message: {error_message}")
        assert error_message == "Epic sadface: Username and password do not match any user in this service"