from selenium.common import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.alert import Alert
from selenium.webdriver.remote.webelement import WebElement
import time


class BasePage:
    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 50, ignored_exceptions=[
            StaleElementReferenceException])  # 20 seconds wait time for actions by default

    def wait_for_element(self, *value: tuple):
        """Wait for element presence."""
        return self.wait.until(EC.presence_of_element_located(*value))

    def wait_for_visibility(self, *value: tuple):
        """Wait for element visibility."""
        return self.wait.until(EC.visibility_of_element_located(*value))

    def wait_for_clickable(self, *value: tuple):
        """Wait for element to be clickable."""
        return self.wait.until(EC.element_to_be_clickable(*value))

    def click_element(self, *value: tuple):
        """Click an element."""
        try:
            element = self.wait_for_clickable(*value)
            element.click()
        except:
            print(f"Element {value} not clickable")
            raise

    def send_keys_to_element(self, value: tuple, text: str):
        """Send keys to an element."""
        element = self.wait_for_element(value)
        element.send_keys(text)

    def get_text_from_element(self, *value: tuple):
        """Get text from an element."""
        element = self.wait_for_element(*value)
        return element.text

    def find_element(self, *value: tuple) -> WebElement:
        """Find a single element."""
        return self.driver.find_element(*value)

    def find_elements(self, *value: tuple):
        """Find multiple elements."""
        return self.driver.find_elements(*value)

    def is_element_present(self, *value: tuple) -> bool:
        """Check if an element is present in the DOM."""
        try:
            self.wait_for_element(*value)
            return True
        except:
            return False

    def is_element_visible(self, *value: tuple) -> bool:
        """Check if an element is visible."""
        try:
            element = self.wait_for_visibility(*value)
            return element.is_displayed()
        except:
            return False

    def is_element_clickable(self, *value: str) -> bool:
        """Check if an element is clickable."""
        try:
            self.wait.until(EC.element_to_be_clickable(*value))
            return True
        except:
            return False

    def is_element_displayed(self, by: By, value: str) -> bool:
        """Check if an element is displayed."""
        try:
            element = self.driver.find_element(by, value)
            return element.is_displayed()
        except:
            return False

    def execute_js(self, script: str):
        """Execute JavaScript."""
        return self.driver.execute_script(script)

    def switch_to_alert(self):
        """Switch to alert."""
        return Alert(self.driver)

    def scroll_to_element(self, *value: tuple):
        """Scroll to an element."""
        time.sleep(2)
        element = self.wait_for_element(*value)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    def hover_over_element(self, value: str):
        """Hover over an element."""
        element = self.wait_for_element(*value)
        ActionChains(self.driver).move_to_element(element).perform()

    def double_click_element(self, *value: tuple):
        """Double click an element."""
        element = self.wait_for_visibility(*value)
        ActionChains(self.driver).double_click(element).perform()

    def right_click_element(self, *value: tuple):
        """Right click an element."""
        element = self.wait_for_visibility(*value)
        ActionChains(self.driver).context_click(element).perform()

    def clear_and_send_keys(self, *value: tuple, text: str):
        """Clear input field and send keys."""
        element = self.wait_for_visibility(*value)
        element.clear()
        element.send_keys(text)

    def switch_to_new_window(self):
        original_window = self.driver.current_window_handle
        """Switch to new window."""
        # Get the list of all window handles
        window_handles = self.driver.window_handles
        print("window_handles ", window_handles)
        self.wait.until(EC.number_of_windows_to_be(len(window_handles)))
        # Switch to the new window
        for handle in window_handles:
            if handle != original_window:
                self.driver.switch_to.window(handle)
                print("current url: ", self.driver.current_url)
                break
        # Optionally, close the new window and switch back
        self.driver.close()
