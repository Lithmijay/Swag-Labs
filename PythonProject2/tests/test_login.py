# tests/test_login_full.py
import unittest
import os
import shutil
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from pages.login_page import LoginPage

class TestSauceDemoLogin(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        # Clean screenshots folder before starting tests
        if os.path.exists("screenshots"):
            shutil.rmtree("screenshots")
        os.mkdir("screenshots")


    # ---------------- Helper Functions ----------------
    def open_fresh_browser(self):
        chrome_options = Options()
        chrome_options.add_argument("--incognito")  # fresh session, no password modal
        chrome_options.add_argument("--start-maximized")
        service = Service("C:/Users/User/PycharmProjects/PythonProject2/drivers/chromedriver.exe")
        driver = webdriver.Chrome(service=service, options=chrome_options)
        driver.get("https://www.saucedemo.com/")
        return driver

    def login(self, driver, username, password):
        login_page = LoginPage(driver)
        login_page.enter_username(username)
        login_page.enter_password(password)
        login_page.click_login()
        return login_page

    # ---------------- Positive Test ----------------
    def test_1_successful_login(self):
        driver = self.open_fresh_browser()
        login_page = self.login(driver, "standard_user", "secret_sauce")

        # Verify redirected to inventory
        self.assertIn("inventory.html", driver.current_url)
        print("Successful login passed")

        # Capture screenshot
        driver.save_screenshot("screenshots/successful_login.png")


        driver.quit()

    # ---------------- Negative Test Helper ----------------
    def run_negative_test(self, username, password, expected_error, screenshot_name):
        driver = self.open_fresh_browser()
        login_page = self.login(driver, username, password)
        error_text = login_page.get_error_message()
        assert expected_error in error_text, f"Expected '{expected_error}' but got '{error_text}'"

        driver.save_screenshot(f"screenshots/{screenshot_name}.png")
        print(f"{screenshot_name} test passed with error: {error_text}")
        driver.quit()

    # ---------------- Negative Tests ----------------
    def test_2_wrong_password(self):
        self.run_negative_test(
            "standard_user",
            "wrong_password",
            "Epic sadface: Username and password do not match any user in this service",
            "wrong_password"
        )

    def test_3_empty_username(self):
        self.run_negative_test(
            "",
            "secret_sauce",
            "Epic sadface: Username is required",
            "empty_username"
        )

    def test_4_empty_password(self):
        self.run_negative_test(
            "standard_user",
            "",
            "Epic sadface: Password is required",
            "empty_password"
        )

    def test_5_locked_out_user(self):
        self.run_negative_test(
            "locked_out_user",
            "secret_sauce",
            "Epic sadface: Sorry, this user has been locked out.",
            "locked_out_user"
        )

if __name__ == "__main__":
    unittest.main()
