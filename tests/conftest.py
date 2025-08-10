import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from config.config_helper import saucedemo_url
from pages.LoginPage import LoginPage
from utils.common_utils import CommonUtils



@pytest.fixture(scope="function")
def setup(request):
    global driver
    chrome_options = Options()
    chrome_options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_leak_detection": False
    })
    # Initialize WebDriver with the configured options
    driver = webdriver.Chrome(options=chrome_options)
    driver.delete_all_cookies()
    driver.maximize_window()
    CommonUtils.get_logger().info("launch sauce demo url")
    driver.get(saucedemo_url.get("url"))
    assert driver.title == "Swag Labs", "Page title is not as expected"
    CommonUtils.get_logger().info("navigated to login screen")
    login_page = LoginPage(driver)
    request.cls.driver = driver
    request.cls.login_page = login_page
    yield driver
    driver.quit()