Prerequisites : 
Below setup is done in windows machine
Need to install python 3.12 and set the path in environment variables
Create a virtual environment for python project
python -m venv myenv
To activate the virtual environment, you'll need to run a separate command:
Linux/macOS: source myenv/bin/activate 
Windows: myenv\Scripts\activate.bat

Install all dependencies from requirements.txt file

1. BasePage.py​
Purpose: This is a base class for page object models in Selenium tests.


Functions:


Provides common utility methods like click_element, send_keys_to_element, wait_for_visibility, scroll_to_element, etc.


Handles waiting, finding elements, clickability checks, and scrolling.


Why Important: Prevents duplication of code across multiple page classes. All other page classes inherit from this.
LoginPage.py​
Purpose: Represents the Login Page.


Functions:


Login to the application with credentials.


Validate login success.


Fetch error messages for failed login attempts.


Why Important: Central entry point to begin user flows.

ProductPage.py
Purpose: Represents the Products Listing Page.


Functions:


Add products to cart by name.


Fetch product price.


Navigate to the cart.


Why Important: Allows interacting with products and preparing the cart for checkout.

CartPage.py​
Purpose: Represents the Cart Page in the application.


Functions:


verify_cart_page() - Checks if cart page is loaded.


added_items_showing_in_cart() - Fetches cart item names.


click_checkout_button() - Proceeds to the checkout page.


Why Important: Helps verify items added to cart and proceed to checkout.


CheckoutPage.py​
Purpose: Represents the Checkout Pages (Information, Overview, Complete).


Functions:


Fill in user information (first name, last name, postal code).


Validate checkout overview page, subtotal, tax, and final total.


Finish checkout and verify success.


Why Important: Simulates and validates the end-to-end checkout process.
config_helper.py​
Purpose: Stores configuration data.


Content:


Contains the URL for the application (https://www.saucedemo.com/).


Why Important: Centralizes configurations to make them easily manageable.



conftest.py
Purpose: Setup file for pytest.


Functions:


Defines a fixture setup() that initializes the Selenium WebDriver (headless Chrome) for tests.


Opens the website and verifies the page title.


Makes driver and login_page available to test classes.


Why Important: Automatically runs before each test, ensuring consistent environment setup.



TestE2E.py​
Purpose: Main test cases.


Contains two tests:


test_e2e_order_flow: Full end-to-end test: login → add products → verify cart → checkout → validate price → complete order.


test_verify_error_message_for_locked_out_user: Checks the error handling when a locked user tries to login.


Why Important: Automates business critical user scenarios.

 common_utils.py​
Purpose: Utility class for common functions.


Functions:


get_logger(): Provides a logger for creating log files.


extract_price(price_text): Extracts price as a float from strings like $29.99.


Why Important: Supports clean code practices and enhances test logging and price validation.


 requirements.txt
requirements.txt file is used in Python projects to list all the dependencies (external libraries or packages) that the project needs to run properly. It makes it easy for others (or automated systems) to install all the required packages by running a single command.
pip install -r requirements.txt
Package
Purpose
selenium
Automates browsers. Used for tasks like web testing and scraping.
pytest
A powerful testing framework for writing and running tests.
pytest-html
A plugin for pytest to generate detailed test reports in HTML format.
setuptools
A library to build and distribute Python packages. It’s needed to package and install projects.

 .gitlab-ci.yml

It’s the configuration file for GitLab CI/CD — GitLab’s automation system.
 It defines what to do and how to do it when you push code to your GitLab repository — like testing, building, or deploying automatically.
The file is written in YAML format.
.gitlab-ci.yml is automating the following:
Set up a Python 3.12 environment.


Start a Chrome browser using Selenium.


Install your Python project dependencies.


Run end-to-end (E2E) Selenium tests.


Save test reports and logs for later viewing.





Command to run test cases:
In local machine : 

Comment the line  driver = webdriver.Remote("http://selenium__standalone-chrome:4444/wd/hub",options=options)

Uncomment the line driver = webdriver.Chrome(options=options)
pytest ./tests/TestE2E.py -s -v --html=reports/report.html



In Gitlab pipeline:
Uncomment the line  driver = webdriver.Remote("http://selenium__standalone-chrome:4444/wd/hub",options=options)
Comment the line driver = webdriver.Chrome(options=options)


Overall:
This entire codebase is a Pytest-based Selenium framework for e2e testing of the Saucedemo application:
It uses Page Object Model (POM) to organize code cleanly.
It is built to run in Gitlab CI/CD pipelines 
It verifies not just page loading but also critical business logic validations like cart count, total price, and order success.






