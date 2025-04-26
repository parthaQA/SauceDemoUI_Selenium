import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from config.config_helper import saucedemo_url
from pages.BasePage import BasePage
from pages.LoginPage import LoginPage
from utils.common_utils import CommonUtils



@pytest.fixture(scope="function")
def setup(request):
    global driver
    # Initialize ChromeOptions
    options = Options()
    options.add_argument("--disable-notifications")
    options.add_argument("--incognito")
    options.add_argument("--headless")  # Run in headless mode for CI
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--no-sandbox")  # Required for running in Docker
    options.add_argument("--disable-gpu")  # Disable GPU for headless mode
    prefs = {"credentials_enable_service": False}
    options.add_experimental_option("prefs", prefs)
    # Initialize WebDriver with the configured options
    # driver = webdriver.Chrome(options=options)
    driver = webdriver.Remote("http://selenium__standalone-chrome:4444/wd/hub",options=options)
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